
import numpy as np

from mosel.skeleton import HUMAN_SKELETON


def pose_data_to_runtime(data):
    """Validate pose JSON and convert it to Mosel's runtime pose format."""

    if not isinstance(data, dict):
        raise ValueError("Pose JSON root must be an object.")

    # Validate metadata.
    metadata = data.get("metadata")

    if not isinstance(metadata, dict):
        raise ValueError("Pose metadata must be an object.")

    if not metadata.get("id") or not metadata.get("name"):
        raise ValueError("Pose metadata requires an id and name.")

    # Validate skeleton compatibility.
    skeleton = data.get("skeleton")

    if not isinstance(skeleton, dict):
        raise ValueError("Pose skeleton reference must be an object.")

    if skeleton.get("id") != HUMAN_SKELETON.skeleton_id:
        raise ValueError(
            f"Unsupported skeleton ID: {skeleton.get('id')}"
        )

    if skeleton.get("version") != HUMAN_SKELETON.version:
        raise ValueError(
            f"Unsupported skeleton version: {skeleton.get('version')}"
        )

    # Validate landmark collection.
    landmarks = data.get("landmarks")

    if not isinstance(landmarks, list):
        raise ValueError("Pose landmarks must be an array.")

    expected_names = HUMAN_SKELETON.landmarks
    expected_set = set(expected_names)
    landmark_map = {}

    for landmark in landmarks:
        if not isinstance(landmark, dict):
            raise ValueError("Each landmark must be an object.")

        name = landmark.get("landmark")

        if name not in expected_set:
            raise ValueError(f"Unknown landmark: {name}")

        if name in landmark_map:
            raise ValueError(f"Duplicate landmark: {name}")

        landmark_map[name] = landmark

    missing = expected_set - set(landmark_map)

    if missing:
        raise ValueError(
            f"Pose is missing required landmarks: {sorted(missing)}"
        )

    # Build coordinates in canonical skeleton order.
    coordinates = []
    position_states = []
    visibility_states = []

    for name in expected_names:
        landmark = landmark_map[name]

        position_state = landmark.get("position_state")
        visibility_state = landmark.get("visibility_state")
        position = landmark.get("position")

        if position_state not in ("KNOWN", "UNAVAILABLE"):
            raise ValueError(
                f"Invalid position state for {name}: {position_state}"
            )

        if visibility_state not in ("SHOWN", "HIDDEN"):
            raise ValueError(
                f"Invalid visibility state for {name}: {visibility_state}"
            )

        if position_state == "KNOWN":
            if not isinstance(position, dict):
                raise ValueError(
                    f"Known landmark {name} requires a position object."
                )

            vector = []

            for axis in ("x", "y", "z"):
                value = position.get(axis)

                if (
                    isinstance(value, bool)
                    or not isinstance(value, (int, float))
                    or not np.isfinite(value)
                ):
                    raise ValueError(
                        f"Invalid {axis} coordinate for {name}."
                    )

                vector.append(float(value))

        else:
            if position is not None:
                raise ValueError(
                    f"Unavailable landmark {name} must have a null position."
                )

            if visibility_state == "SHOWN":
                raise ValueError(
                    f"Landmark {name} cannot be SHOWN while UNAVAILABLE."
                )

            vector = [np.nan, np.nan, np.nan]

        coordinates.append(vector)
        position_states.append(position_state)
        visibility_states.append(visibility_state)

    coordinates = np.asarray(coordinates, dtype=np.float32)

    return {
        "source_data": data,
        "metadata": metadata,
        "skeleton": skeleton,
        "landmark_names": expected_names,
        "coordinates": coordinates,
        "position_states": tuple(position_states),
        "visibility_states": tuple(visibility_states),
        "orientation": data.get("orientation", {})
    }
