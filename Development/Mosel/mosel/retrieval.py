"""Deterministic, explainable metadata-based pose retrieval."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable

from .library import PoseLibrary, PoseRecord


def _normalise(value: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", value.casefold()))


def _contains_term(text: str, term: str) -> bool:
    normal_text = f" {_normalise(text)} "
    normal_term = _normalise(term)
    return bool(normal_term) and f" {normal_term} " in normal_text


@dataclass(frozen=True)
class PoseRequest:
    """Structured retrieval request.

    Hard constraints remove candidates. Preferences contribute to ranking.
    A natural-language interpreter can produce this object later, but is not
    part of this module.
    """

    category: str | None = None
    required_tags: tuple[str, ...] = ()
    excluded_terms: tuple[str, ...] = ()
    preferred_terms: tuple[str, ...] = ()
    facing_direction: str | None = None
    head_orientation: str | None = None
    head_pitch: float | None = None
    head_pitch_tolerance: float = 10.0
    limit: int = 5

    def __post_init__(self) -> None:
        if self.limit < 1:
            raise ValueError("limit must be at least 1")
        if self.head_pitch_tolerance < 0:
            raise ValueError("head_pitch_tolerance cannot be negative")
        if self.head_pitch is not None and isinstance(self.head_pitch, bool):
            raise ValueError("head_pitch must be numeric")


@dataclass(frozen=True)
class CandidateResult:
    pose: PoseRecord
    score: float
    matched_preferences: tuple[str, ...] = ()
    rejected_reason: str | None = None


@dataclass(frozen=True)
class RetrievalResult:
    selected: PoseRecord | None
    candidates: tuple[CandidateResult, ...]
    rejected: tuple[CandidateResult, ...]
    message: str


def _searchable_text(pose: PoseRecord) -> str:
    metadata = pose.metadata
    fields = [metadata.get("name", ""), metadata.get("description", ""), metadata.get("category", "")]
    fields.extend(metadata.get("tags", []))
    fields.extend(metadata.get("aliases", []))
    return " ".join(str(value) for value in fields)


def _reject_reason(pose: PoseRecord, request: PoseRequest) -> str | None:
    metadata = pose.metadata
    orientation = pose.orientation

    if request.category and _normalise(metadata.get("category", "")) != _normalise(request.category):
        return f"category mismatch (requires '{request.category}')"

    tags = {_normalise(tag) for tag in metadata.get("tags", [])}
    for required_tag in request.required_tags:
        if _normalise(required_tag) not in tags:
            return f"missing required tag '{required_tag}'"

    searchable = _searchable_text(pose)
    for excluded in request.excluded_terms:
        if _contains_term(searchable, excluded):
            return f"contains excluded term '{excluded}'"

    if request.facing_direction:
        actual = orientation.get("facing_direction")
        if actual is None or _normalise(str(actual)) != _normalise(request.facing_direction):
            return f"facing_direction mismatch (requires '{request.facing_direction}')"

    if request.head_orientation:
        actual = orientation.get("head_orientation")
        if actual is None or _normalise(str(actual)) != _normalise(request.head_orientation):
            return f"head_orientation mismatch (requires '{request.head_orientation}')"

    if request.head_pitch is not None:
        actual = orientation.get("head_pitch")
        if not isinstance(actual, (int, float)) or isinstance(actual, bool):
            return "head_pitch unavailable"
        if abs(float(actual) - float(request.head_pitch)) > request.head_pitch_tolerance:
            return f"head_pitch outside tolerance (requires {request.head_pitch} ± {request.head_pitch_tolerance})"

    return None


def retrieve(library: PoseLibrary, request: PoseRequest) -> RetrievalResult:
    """Rank poses and return an explanation for every included/excluded pose.

    Each distinct preferred term contributes one point when it appears as a
    complete phrase in the metadata text. Category and explicit required
    constraints are filters, not score bonuses. Ties are resolved by stable
    pose ID ordering so repeated runs return the same result.
    """
    if not library.poses:
        library.load()

    accepted: list[CandidateResult] = []
    rejected: list[CandidateResult] = []

    for pose in library.poses:
        reason = _reject_reason(pose, request)
        if reason:
            rejected.append(CandidateResult(pose=pose, score=0.0, rejected_reason=reason))
            continue

        text = _searchable_text(pose)
        matched = tuple(
            term for term in request.preferred_terms
            if _contains_term(text, term)
        )
        score = float(len({_normalise(term) for term in matched}))
        accepted.append(CandidateResult(pose=pose, score=score, matched_preferences=matched))

    accepted.sort(key=lambda item: (-item.score, item.pose.pose_id.casefold()))
    rejected.sort(key=lambda item: item.pose.pose_id.casefold())
    ranked = tuple(accepted[:request.limit])

    if not ranked:
        message = "No suitable pose matched the hard requirements."
        selected = None
    elif ranked[0].score == 0:
        message = "No preference matched; returning a deterministic fallback that satisfies the hard requirements."
        selected = ranked[0].pose
    else:
        message = f"Selected the highest-ranked pose with {ranked[0].score:g} preference match(es)."
        selected = ranked[0].pose

    return RetrievalResult(
        selected=selected,
        candidates=ranked,
        rejected=tuple(rejected),
        message=message,
    )
