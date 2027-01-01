
"""Mosel Human v1.0 skeleton definition.

Defines the primary anatomical landmarks, reference coordinates,
graph connections, and supported detail sets.

Coordinate convention:
    +X = viewer's right
    -X = viewer's left
    +Y = up
    -Y = down
    Z  = reserved (inactive in the current 2D implementation)

Landmark names use character-anatomical left and right.
"""

from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

import numpy as np


# ---------------------------------------------------------------------
# Skeleton metadata
# ---------------------------------------------------------------------

SKELETON_ID = "human"
SKELETON_NAME = "Mosel Human"
SKELETON_VERSION = "1.0"


# ---------------------------------------------------------------------
# Primary landmarks
# ---------------------------------------------------------------------

LANDMARKS = (
    "head",
    "neck",
    "sternum",
    "spine",
    "tailbone",
    "left_shoulder",
    "right_shoulder",
    "left_elbow",
    "right_elbow",
    "left_wrist",
    "right_wrist",
    "left_hip",
    "right_hip",
    "left_knee",
    "right_knee",
    "left_ankle",
    "right_ankle",
)


# ---------------------------------------------------------------------
# Default anatomical reference coordinates
# ---------------------------------------------------------------------

# Coordinates are defined in the reference skeleton's coordinate
# system. They are not stored-pose coordinates.
#
# For a front-facing character:
#   Character-left  = positive X
#   Character-right = negative X

DEFAULT_COORDINATES = MappingProxyType({
    "head":           (0.0,  0.7,  0.0),
    "neck":           (0.0,  0.6,  0.0),
    "sternum":        (0.0,  0.3,  0.0),
    "spine":          (0.0,  0.0,  0.0),
    "tailbone":       (0.0, -0.3,  0.0),

    "left_shoulder":  (0.3,  0.45, 0.0),
    "right_shoulder": (-0.3, 0.45, 0.0),

    "left_elbow":     (0.5,  -0.4, 0.0),
    "right_elbow":    (-0.5, -0.4, 0.0),

    "left_wrist":     (0.8,  -0.1, 0.0),
    "right_wrist":    (-0.8, -0.1, 0.0),

    "left_hip":       (0.2,  -0.2, 0.0),
    "right_hip":      (-0.2, -0.2, 0.0),

    "left_knee":      (0.4,  -0.6, 0.0),
    "right_knee":     (-0.4, -0.6, 0.0),

    "left_ankle":     (0.3,  -0.8, 0.0),
    "right_ankle":    (-0.3, -0.8, 0.0),
})


# ---------------------------------------------------------------------
# Primary skeleton graph connections
# ---------------------------------------------------------------------

# The skeleton is a graph, not a rigid hierarchy.
# A landmark may connect to multiple other landmarks.

CONNECTIONS = (
    # Central body
    ("head", "neck"),
    ("neck", "sternum"),
    ("sternum", "spine"),
    ("spine", "tailbone"),

    # Shoulder connections
    ("neck", "left_shoulder"),
    ("neck", "right_shoulder"),
    ("sternum", "left_shoulder"),
    ("sternum", "right_shoulder"),

    # Left arm
    ("left_shoulder", "left_elbow"),
    ("left_elbow", "left_wrist"),

    # Right arm
    ("right_shoulder", "right_elbow"),
    ("right_elbow", "right_wrist"),

    # Hip connections
    ("tailbone", "left_hip"),
    ("tailbone", "right_hip"),
    ("spine", "left_hip"),
    ("spine", "right_hip"),

    # Left leg
    ("left_hip", "left_knee"),
    ("left_knee", "left_ankle"),

    # Right leg
    ("right_hip", "right_knee"),
    ("right_knee", "right_ankle"),
)


# ---------------------------------------------------------------------
# Supported detail sets
# ---------------------------------------------------------------------

DETAIL_SETS = (
    "hand",
    "foot",
    "face",
)


# ---------------------------------------------------------------------
# Skeleton definition
# ---------------------------------------------------------------------

@dataclass(frozen=True)
class SkeletonDefinition:
    skeleton_id: str
    name: str
    version: str
    landmarks: tuple[str, ...]
    coordinates: Mapping[str, tuple[float, float, float]]
    connections: tuple[tuple[str, str], ...]
    detail_sets: tuple[str, ...]

    def validate(self) -> None:
        """Validate the skeleton definition."""

        landmark_set = set(self.landmarks)

        if len(landmark_set) != len(self.landmarks):
            raise ValueError("Duplicate landmark IDs detected.")

        if set(self.coordinates) != landmark_set:
            missing = landmark_set - set(self.coordinates)
            extra = set(self.coordinates) - landmark_set

            raise ValueError(
                f"Coordinate mismatch. Missing: {missing}; Extra: {extra}"
            )

        for landmark, position in self.coordinates.items():
            if position is None:
                raise ValueError(
                    f"Reference coordinate missing for '{landmark}'."
                )

            if len(position) != 3:
                raise ValueError(
                    f"Landmark '{landmark}' must have three coordinates."
                )

            if not all(np.isfinite(value) for value in position):
                raise ValueError(
                    f"Landmark '{landmark}' has a non-finite coordinate."
                )

        for first, second in self.connections:
            if first not in landmark_set:
                raise ValueError(
                    f"Unknown landmark in connection: '{first}'."
                )

            if second not in landmark_set:
                raise ValueError(
                    f"Unknown landmark in connection: '{second}'."
                )

            if first == second:
                raise ValueError(
                    f"Self-connection detected: '{first}'."
                )

        if len(set(self.connections)) != len(self.connections):
            raise ValueError("Duplicate graph connections detected.")

    def coordinates_array(self) -> np.ndarray:
        """Return reference coordinates as a float32 NumPy array.

        Array order matches self.landmarks.
        Each row represents one landmark in XYZ order.
        """

        return np.asarray(
            [self.coordinates[name] for name in self.landmarks],
            dtype=np.float32,
        )


# ---------------------------------------------------------------------
# Human v1.0 instance
# ---------------------------------------------------------------------

HUMAN_SKELETON = SkeletonDefinition(
    skeleton_id=SKELETON_ID,
    name=SKELETON_NAME,
    version=SKELETON_VERSION,
    landmarks=LANDMARKS,
    coordinates=DEFAULT_COORDINATES,
    connections=CONNECTIONS,
    detail_sets=DETAIL_SETS,
)

# Validate the definition immediately when this module is imported.
HUMAN_SKELETON.validate()
