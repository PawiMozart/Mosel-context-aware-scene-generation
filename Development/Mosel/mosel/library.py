"""Filesystem-backed pose library for Mosel's deterministic retrieval core."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


class PoseLibraryError(ValueError):
    """Raised when a pose library entry is invalid or incompatible."""


@dataclass(frozen=True)
class PoseRecord:
    """A validated pose JSON document and its source path."""

    data: dict[str, Any]
    path: Path

    @property
    def metadata(self) -> dict[str, Any]:
        return self.data["metadata"]

    @property
    def orientation(self) -> dict[str, Any]:
        value = self.data.get("orientation", {})
        return value if isinstance(value, dict) else {}

    @property
    def pose_id(self) -> str:
        return str(self.metadata["id"])

    @property
    def name(self) -> str:
        return str(self.metadata["name"])


class PoseLibrary:
    """Loads and indexes compatible JSON poses from a directory.

    Validation here deliberately focuses on library identity and metadata.
    The existing ComfyUI pose loader remains responsible for full landmark
    coordinate/state validation before a pose is used for rendering.
    """

    def __init__(
        self,
        directory: str | Path,
        *,
        skeleton_id: str = "human",
        skeleton_version: str = "1.0",
    ) -> None:
        self.directory = Path(directory).expanduser().resolve()
        self.skeleton_id = skeleton_id
        self.skeleton_version = skeleton_version
        self._poses: tuple[PoseRecord, ...] = ()

    @property
    def poses(self) -> tuple[PoseRecord, ...]:
        return self._poses

    def load(self) -> tuple[PoseRecord, ...]:
        if not self.directory.is_dir():
            raise FileNotFoundError(f"Pose library directory does not exist: {self.directory}")

        records: list[PoseRecord] = []
        seen_ids: dict[str, Path] = {}
        errors: list[str] = []

        for path in sorted(self.directory.glob("*.json"), key=lambda p: p.name.casefold()):
            try:
                with path.open("r", encoding="utf-8") as handle:
                    data = json.load(handle)
                self._validate_document(data, path)
                record = PoseRecord(data=data, path=path)
                if record.pose_id in seen_ids:
                    raise PoseLibraryError(
                        f"Duplicate pose ID '{record.pose_id}' also exists in {seen_ids[record.pose_id].name}."
                    )
                seen_ids[record.pose_id] = path
                records.append(record)
            except (OSError, json.JSONDecodeError, PoseLibraryError) as exc:
                errors.append(f"{path.name}: {exc}")

        if errors:
            details = "\n".join(f" - {error}" for error in errors)
            raise PoseLibraryError(f"Pose library contains invalid entries:\n{details}")

        self._poses = tuple(records)
        return self._poses

    def _validate_document(self, data: Any, path: Path) -> None:
        if not isinstance(data, dict):
            raise PoseLibraryError("JSON root must be an object.")
        if data.get("schema_version") != "1.0":
            raise PoseLibraryError(f"Unsupported schema_version: {data.get('schema_version')!r}.")

        metadata = data.get("metadata")
        if not isinstance(metadata, dict):
            raise PoseLibraryError("'metadata' must be an object.")
        for field in ("id", "name", "description", "category"):
            if not isinstance(metadata.get(field), str) or not metadata[field].strip():
                raise PoseLibraryError(f"metadata.{field} must be a non-empty string.")
        for field in ("tags", "aliases"):
            values = metadata.get(field, [])
            if not isinstance(values, list) or any(not isinstance(v, str) for v in values):
                raise PoseLibraryError(f"metadata.{field} must be an array of strings.")

        skeleton = data.get("skeleton")
        if not isinstance(skeleton, dict):
            raise PoseLibraryError("'skeleton' must be an object.")
        if skeleton.get("id") != self.skeleton_id:
            raise PoseLibraryError(f"Incompatible skeleton ID: {skeleton.get('id')!r}.")
        if skeleton.get("version") != self.skeleton_version:
            raise PoseLibraryError(f"Incompatible skeleton version: {skeleton.get('version')!r}.")

        orientation = data.get("orientation", {})
        if orientation is not None and not isinstance(orientation, dict):
            raise PoseLibraryError("'orientation' must be an object when supplied.")

    def get(self, pose_id: str) -> PoseRecord | None:
        return next((pose for pose in self._poses if pose.pose_id == pose_id), None)


def load_pose_library(
    directory: str | Path,
    *,
    skeleton_id: str = "human",
    skeleton_version: str = "1.0",
) -> PoseLibrary:
    """Convenience constructor that returns an already-loaded library."""
    library = PoseLibrary(
        directory,
        skeleton_id=skeleton_id,
        skeleton_version=skeleton_version,
    )
    library.load()
    return library
