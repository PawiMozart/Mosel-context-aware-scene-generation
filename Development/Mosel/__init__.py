
from pathlib import Path
import sys
WEB_DIRECTORY = "./web/js"
# Make the extension's root available for package imports.
_EXTENSION_ROOT = str(Path(__file__).resolve().parent)

if _EXTENSION_ROOT not in sys.path:
    sys.path.insert(0, _EXTENSION_ROOT)

from mosel_comfyui.node_mappings import (
    NODE_CLASS_MAPPINGS,
    NODE_DISPLAY_NAME_MAPPINGS,
)

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
]
