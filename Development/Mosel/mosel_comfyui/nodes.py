import json
from pathlib import Path
import torch
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import json
from mosel.skeleton import HUMAN_SKELETON
from .pose_validation import pose_data_to_runtime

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
            return (pose_data_to_runtime(data),)
        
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