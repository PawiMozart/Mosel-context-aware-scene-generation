
"""Mosel Python Interface (PI) ComfyUI node."""

import json

from mosel.library import PoseLibrary
from .pose_validation import pose_data_to_runtime


def parse_pi_command(commands):
    """Parse and validate a PI command.

    Expected format:
        pull{"pose_id":"mosel_core:example_pose"}
    """

    if not isinstance(commands, str):
        raise TypeError("PI commands must be a string.")

    command = commands.strip()

    if not command:
        raise ValueError("PI command cannot be empty.")

    # Separate the command name from its JSON payload.
    command_name, separator, payload = command.partition("{")

    if not separator:
        raise ValueError("PI command is missing its JSON payload.")

    if command_name.strip() != "pull":
        raise ValueError(
            f"Unsupported PI command: {command_name.strip()}"
        )

    # Restore the opening brace removed by partition().
    payload = "{" + payload

    try:
        arguments = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON in PI command: {exc}"
        ) from exc

    if not isinstance(arguments, dict):
        raise ValueError("PI command arguments must be a JSON object.")

    if set(arguments.keys()) != {"pose_id"}:
        raise ValueError(
            "The pull command requires exactly one argument: pose_id."
        )

    pose_id = arguments["pose_id"]

    if not isinstance(pose_id, str) or not pose_id.strip():
        raise ValueError("pose_id must be a non-empty string.")

    return pose_id


class MoselPoseInterface:
    """Executes commands against a loaded Mosel pose library."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "commands": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True
                    }
                ),
                "pose_library": ("MOSEL_POSE_LIBRARY",)
            }
        }

    RETURN_TYPES = ("MOSEL_POSE",)
    RETURN_NAMES = ("pose",)

    FUNCTION = "execute"
    CATEGORY = "Mosel/Interface"

    def execute(self, commands, pose_library):

        # Validate the supplied library.
        if not isinstance(pose_library, PoseLibrary):
            raise TypeError(
                "Invalid Mosel pose library input."
            )

        # Parse the LLM command.
        pose_id = parse_pi_command(commands)

        # Retrieve the exact requested pose.
        record = pose_library.get(pose_id)

        if record is None:
            raise ValueError(
                f"Pose ID not found in library: {pose_id}"
            )

        # Validate and convert the pose into Mosel's runtime format.
        pose = pose_data_to_runtime(record.data)

        return (pose,)
