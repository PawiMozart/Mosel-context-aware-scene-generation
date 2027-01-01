
from .llm_nodes import (
    MoselPoseLibraryLoader, 
    MoselLLMLoader,)
 
from .pi_nodes import MoselPoseInterface

from .nodes import (
    MoselInstallationCheck,
    MoselPoseLoader,
    MoselPoseInspector,
    MoselPoseViewer,
    MoselPoseEditor,
)
NODE_CLASS_MAPPINGS = {
    "MoselInstallationCheck": MoselInstallationCheck, 
    "MoselPoseLoader" : MoselPoseLoader,
    "MoselPoseInspector" : MoselPoseInspector,
    "MoselPoseViewer": MoselPoseViewer,
    "MoselPoseEditor" : MoselPoseEditor,
    "MoselPoseLibraryLoader": MoselPoseLibraryLoader,
    "MoselLLMLoader": MoselLLMLoader,
    "MoselPoseInterface": MoselPoseInterface,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "MoselInstallationCheck": "Mosel Installation Check", 
    "MoselPoseLoader" : "Loads a pose for debugging purposes",
    "MoselPoseInspector" : "Loads the pose for inspection; debugging purposes",
    "MoselPoseViewer": "Mosel Pose Viewer",
    "MoselPoseEditor" : "Mosel Pose Editor",
    "MoselPoseLibraryLoader": "Mosel Pose Library Loader",
    "MoselLLMLoader": "Mosel LLM Loader (llama.cpp)",
    "MoselPoseInterface": "Mosel Python Interface",
}
