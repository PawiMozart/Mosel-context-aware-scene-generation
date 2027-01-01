
"""Mosel ComfyUI LLM nodes using llama.cpp."""

from __future__ import annotations

import gc
import json
import threading
from pathlib import Path

from mosel.library import PoseLibrary, load_pose_library


POSE_DIRECTORY = Path(__file__).resolve().parents[1] / "data" / "poses"
NO_MODELS = "<no GGUF models found>"

DEFAULT_SYSTEM_PROMPT = """You are Mosel's pose-library selector.

Choose the single pose whose metadata best matches the user's description.

Only select a pose whose exact ID appears in the supplied library.
Never invent or alter pose IDs.

Return only one PI command using this format:
pull{"pose_id":"<exact pose ID>"}

If no pose is suitable, return exactly:
NO_MATCH

Do not include explanations, markdown, or additional text."""


def model_directory():
    import folder_paths

    directory = Path(folder_paths.models_dir) / "mosel" / "llm"
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def available_models():
    models = sorted(
        p.name for p in model_directory().glob("*.gguf")
        if p.is_file()
    )
    return models or [NO_MODELS]


def library_metadata(library):
    """Give the LLM metadata only, never landmark coordinates."""

    entries = []

    for record in library.poses:
        metadata = record.metadata

        entries.append({
            "id": metadata.get("id"),
            "name": metadata.get("name"),
            "description": metadata.get("description"),
            "category": metadata.get("category"),
            "tags": metadata.get("tags", []),
            "aliases": metadata.get("aliases", []),
            "orientation": record.orientation,
        })

    if not entries:
        raise ValueError("The pose library is empty.")

    return json.dumps(entries, ensure_ascii=False)


class MoselPoseLibraryLoader:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "library_path": (
                    "STRING",
                    {
                        "default": str(POSE_DIRECTORY),
                        "multiline": False
                    }
                )
            }
        }

    RETURN_TYPES = ("MOSEL_POSE_LIBRARY",)
    RETURN_NAMES = ("pose_library",)

    FUNCTION = "load_library"
    CATEGORY = "Mosel/Pose Library"

    def load_library(self, library_path):

        library = load_pose_library(
            Path(library_path).expanduser()
        )

        if not library.poses:
            raise ValueError("No poses found.")

        return (library,)


class MoselLLMLoader:

    _model = None
    _model_key = None
    _lock = threading.RLock()

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {

                "model_name": (available_models(),),

                "prompt": (
                    "STRING",
                    {
                        "default": "",
                        "multiline": True
                    }
                ),

                "pose_library": ("MOSEL_POSE_LIBRARY",),

                "max_tokens": (
                    "INT",
                    {
                        "default": 128,
                        "min": 1,
                        "max": 4096
                    }
                ),

                "temp": (
                    "FLOAT",
                    {
                        "default": 0.1,
                        "min": 0.0,
                        "max": 2.0,
                        "step": 0.01
                    }
                ),

                "system_prompt": (
                    "STRING",
                    {
                        "default": DEFAULT_SYSTEM_PROMPT,
                        "multiline": True
                    }
                ),

                "context": (
                    "INT",
                    {
                        "default": 8192,
                        "min": 512,
                        "max": 32768,
                        "step": 256
                    }
                )
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("commands",)

    FUNCTION = "generate_command"
    CATEGORY = "Mosel/LLM"

    @classmethod
    def get_model(cls, model_path, context):

        key = (str(model_path.resolve()), context)

        if cls._model is not None and cls._model_key == key:
            return cls._model

        # Release the previous model before loading another.
        cls._model = None
        cls._model_key = None
        gc.collect()

        try:
            from llama_cpp import Llama
        except ImportError as exc:
            raise RuntimeError(
                "llama-cpp-python is not installed in ComfyUI's "
                "Python environment."
            ) from exc

        cls._model = Llama(
            model_path=str(model_path),
            n_ctx=context,
            n_gpu_layers=-1,
            verbose=False
        )

        cls._model_key = key

        return cls._model

    def generate_command(
        self,
        model_name,
        prompt,
        pose_library,
        max_tokens,
        temp,
        system_prompt,
        context
    ):

        if model_name == NO_MODELS:
            raise FileNotFoundError(
                f"No GGUF models found in {model_directory()}"
            )

        model_path = model_directory() / model_name

        if not model_path.is_file():
            raise FileNotFoundError(model_path)

        if not isinstance(pose_library, PoseLibrary):
            raise TypeError("Invalid Mosel pose library input.")

        if not prompt.strip():
            raise ValueError("Pose description cannot be empty.")

        if max_tokens >= context:
            raise ValueError(
                "max_tokens must be smaller than context."
            )

        metadata = library_metadata(pose_library)

        user_message = (
            "POSE LIBRARY METADATA:\n"
            f"{metadata}\n\n"
            "USER POSE DESCRIPTION:\n"
            f"{prompt}\n\n"
            "Select the best matching pose and return the PI command."
        )

        with self._lock:

            model = self.get_model(model_path, context)

            result = model.create_chat_completion(
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                max_tokens=max_tokens,
                temperature=temp
            )

        command = result["choices"][0]["message"]["content"]

        if not command or not command.strip():
            raise RuntimeError("The LLM returned an empty response.")

        return (command.strip(),)
