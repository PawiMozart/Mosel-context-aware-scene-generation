import json
from pathlib import Path
import torch
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import json
from mosel.skeleton import HUMAN_SKELETON


POSE_DIRECTORY = Path(__file__).resolve().parents[1] / "data" / "poses"


class MoselInstallationCheck:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {}
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("status",)
    FUNCTION = "check_installation"
    CATEGORY = "Mosel/Development"

    def check_installation(self):
        return ("Mosel extension loaded successfully.",)


class MoselPoseLoader:
    @classmethod
    def INPUT_TYPES(cls):
        POSE_DIRECTORY.mkdir(parents=True, exist_ok=True)

        pose_files = sorted(
            file.name
            for file in POSE_DIRECTORY.glob("*.json")
            if file.is_file()
        )

        if not pose_files:
            pose_files = ["<no poses found>"]

        return {
            "required": {
                "pose_file": (pose_files,)
            }
        }

    RETURN_TYPES = ("MOSEL_POSE",)
    RETURN_NAMES = ("pose",)
    FUNCTION = "load_pose"
    CATEGORY = "Mosel/Pose Library"

    def load_pose(self, pose_file):
        if pose_file == "<no poses found>":
            raise ValueError("No pose JSON files were found in the pose library.")

        file_path = (POSE_DIRECTORY / pose_file).resolve()

        if file_path.parent != POSE_DIRECTORY.resolve():
            raise ValueError("Invalid pose file path.")

        if not file_path.is_file() or file_path.suffix.lower() != ".json":
            raise FileNotFoundError(f"Pose file not found: {pose_file}")

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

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

                # NaN represents an unavailable coordinate, not a real position.
                vector = [np.nan, np.nan, np.nan]

            coordinates.append(vector)
            position_states.append(position_state)
            visibility_states.append(visibility_state)

        coordinates = np.asarray(coordinates, dtype=np.float32)

        # Construct the runtime pose object.
        pose = {
            "source_data": data,
            "metadata": metadata,
            "skeleton": skeleton,
            "landmark_names": expected_names,
            "coordinates": coordinates,
            "position_states": tuple(position_states),
            "visibility_states": tuple(visibility_states),
            "orientation": data.get("orientation", {})
        }

        return (pose,)
        
class MoselPoseInspector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "pose": ("MOSEL_POSE",)
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("report",)
    FUNCTION = "inspect_pose"
    CATEGORY = "Mosel/Development"

    def inspect_pose(self, pose):
        coordinates = pose["coordinates"]

        lines = [
            "MOSEL POSE INSPECTION",
            "=====================",
            f"Name: {pose['metadata']['name']}",
            f"ID: {pose['metadata']['id']}",
            f"Skeleton: {pose['skeleton']['id']}",
            f"Version: {pose['skeleton']['version']}",
            f"Coordinate shape: {coordinates.shape}",
            f"Coordinate dtype: {coordinates.dtype}",
            "",
            "LANDMARK COORDINATES",
            "--------------------"
        ]

        for name, position, position_state, visibility_state in zip(
            pose["landmark_names"],
            coordinates,
            pose["position_states"],
            pose["visibility_states"]
        ):
            lines.append(
                f"{name}: {position.tolist()} | "
                f"{position_state} | {visibility_state}"
            )

        return ("\n".join(lines),)
        
class MoselPoseViewer:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "pose": ("MOSEL_POSE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    FUNCTION = "view_pose"
    CATEGORY = "Mosel/Pose Library"

    def view_pose(self, pose):
        width = 640
        height = 640
        padding = 80
        radius = 6

        # Read the canonical skeleton definition.
        landmark_names = pose["landmark_names"]
        coordinates = pose["coordinates"]
        position_states = pose["position_states"]
        visibility_states = pose["visibility_states"]

        landmark_indices = {
            name: index for index, name in enumerate(landmark_names)
        }

        # Keep only landmarks with usable coordinates.
        known_positions = {}

        for index, name in enumerate(landmark_names):
            if position_states[index] != "KNOWN":
                continue

            position = coordinates[index]

            if not np.all(np.isfinite(position[:2])):
                continue

            known_positions[name] = (
                float(position[0]),
                float(position[1]),
            )

        image = Image.new("RGB", (width, height), "white")
        draw = ImageDraw.Draw(image)
        font = ImageFont.load_default()

        # Header.
        pose_name = pose["metadata"].get("name", "Unnamed Pose")
        skeleton_version = pose["skeleton"].get("version", "Unknown")

        draw.text(
            (20, 18),
            f"{pose_name} | Skeleton v{skeleton_version}",
            fill="black",
            font=font,
        )

        # Calculate an automatic 2D projection from known coordinates.
        if known_positions:
            x_values = [position[0] for position in known_positions.values()]
            y_values = [position[1] for position in known_positions.values()]

            min_x, max_x = min(x_values), max(x_values)
            min_y, max_y = min(y_values), max(y_values)

            range_x = max(max_x - min_x, 0.01)
            range_y = max(max_y - min_y, 0.01)

            scale = min(
                (width - 2 * padding) / range_x,
                (height - 2 * padding) / range_y,
            )

            centre_x = (min_x + max_x) / 2
            centre_y = (min_y + max_y) / 2

            def project(position):
                x, y = position

                pixel_x = width / 2 + (x - centre_x) * scale
                pixel_y = height / 2 - (y - centre_y) * scale

                return int(pixel_x), int(pixel_y)

            projected_positions = {
                name: project(position)
                for name, position in known_positions.items()
            }

            # Draw connections using the canonical skeleton graph.
            for start_name, end_name in HUMAN_SKELETON.connections:
                if (
                    start_name not in projected_positions
                    or end_name not in projected_positions
                ):
                    continue

                start = projected_positions[start_name]
                end = projected_positions[end_name]

                start_index = landmark_indices[start_name]
                end_index = landmark_indices[end_name]

                is_hidden = (
                    visibility_states[start_index] == "HIDDEN"
                    or visibility_states[end_index] == "HIDDEN"
                )

                if is_hidden:
                    # Dashed line for connections involving hidden landmarks.
                    dx = end[0] - start[0]
                    dy = end[1] - start[1]
                    length = max((dx * dx + dy * dy) ** 0.5, 1)

                    dash_length = 8
                    gap_length = 5
                    distance = 0

                    while distance < length:
                        next_distance = min(
                            distance + dash_length,
                            length,
                        )

                        x1 = start[0] + dx * distance / length
                        y1 = start[1] + dy * distance / length
                        x2 = start[0] + dx * next_distance / length
                        y2 = start[1] + dy * next_distance / length

                        draw.line(
                            (x1, y1, x2, y2),
                            fill="gray",
                            width=2,
                        )

                        distance += dash_length + gap_length
                else:
                    draw.line(
                        (start, end),
                        fill="black",
                        width=3,
                    )

            # Draw landmark points and labels.
            for name, point in projected_positions.items():
                index = landmark_indices[name]
                visibility = visibility_states[index]

                x, y = point
                bounds = (
                    x - radius,
                    y - radius,
                    x + radius,
                    y + radius,
                )

                if visibility == "SHOWN":
                    draw.ellipse(
                        bounds,
                        fill="black",
                        outline="black",
                    )
                else:
                    # Hollow marker for a known but hidden landmark.
                    draw.ellipse(
                        bounds,
                        fill="white",
                        outline="gray",
                        width=2,
                    )

                draw.text(
                    (x + 10, y - 7),
                    name,
                    fill="black" if visibility == "SHOWN" else "gray",
                    font=font,
                )

        else:
            draw.text(
                (20, 60),
                "No landmarks have usable positions.",
                fill="red",
                font=font,
            )

        # Report landmarks whose positions are unavailable.
        unavailable = [
            name
            for index, name in enumerate(landmark_names)
            if position_states[index] == "UNAVAILABLE"
        ]

        if unavailable:
            unavailable_text = "Unavailable: " + ", ".join(unavailable)
            draw.text(
                (20, height - 25),
                unavailable_text,
                fill="gray",
                font=font,
            )

        # Convert the Pillow image into a ComfyUI IMAGE tensor.
        image_array = np.asarray(image).astype(np.float32) / 255.0
        image_tensor = torch.from_numpy(image_array)[None, ...]

        return (image_tensor,)




class MoselPoseEditor:
    """
    Developer tool for visually editing a loaded Mosel pose.

    The editor sends the original pose to the frontend.
    It does not modify the source pose or library file.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "pose": ("MOSEL_POSE",),
            }
        }

    RETURN_TYPES = ()
    RETURN_NAMES = ()

    FUNCTION = "open_editor"
    CATEGORY = "Mosel/Development"

    OUTPUT_NODE = True

    def open_editor(self, pose):
        source_data = pose.get("source_data")

        if not isinstance(source_data, dict):
            raise ValueError(
                "The supplied pose does not contain its original JSON data."
            )

        # Send the original pose and canonical skeleton definition
        # to the frontend.
        editor_data = {
            "pose": source_data,
            "landmarks": list(HUMAN_SKELETON.landmarks),
            "connections": [
                list(connection)
                for connection in HUMAN_SKELETON.connections
            ],
        }

        return {
            "ui": {
                "pose_data": [
                    json.dumps(editor_data, allow_nan=False)
                ]
            }
        }