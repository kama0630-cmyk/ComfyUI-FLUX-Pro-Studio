from .sage_fallback import ensure_sageattention_safe_fallback
from .studio_controllers import (
    FluxStudioDetailDaemonPatcher,
    FluxStudioFinalSaveGate,
    FluxStudioModeSwitch,
    FluxStudioPreviewPolishSwitch,
    FluxStudioQualityMaster,
    FluxStudioResolutionSelector,
    FluxStudioVRAMCleanup,
)

try:
    ensure_sageattention_safe_fallback()
except Exception:
    pass

WEB_DIRECTORY = "./web"

NODE_CLASS_MAPPINGS = {
    "FluxStudioModeSwitch": FluxStudioModeSwitch,
    "FluxStudioResolutionSelector": FluxStudioResolutionSelector,
    "FluxStudioPreviewPolishSwitch": FluxStudioPreviewPolishSwitch,
    "FluxStudioFinalSaveGate": FluxStudioFinalSaveGate,
    "FluxStudioDetailDaemonPatcher": FluxStudioDetailDaemonPatcher,
    "FluxStudioQualityMaster": FluxStudioQualityMaster,
    "FluxStudioVRAMCleanup": FluxStudioVRAMCleanup,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "FluxStudioModeSwitch": "FLUX Studio Mode Switch (T2I / I2I / Inpaint)",
    "FluxStudioResolutionSelector": "FLUX Studio Resolution Preset Selector",
    "FluxStudioPreviewPolishSwitch": "FLUX Studio 4-Stage Preview & Polish Switch",
    "FluxStudioFinalSaveGate": "FLUX Studio Smart Final Save Gate",
    "FluxStudioDetailDaemonPatcher": "FLUX Studio Detail Daemon Patcher",
    "FluxStudioQualityMaster": "FLUX Studio Quality Master Finisher",
    "FluxStudioVRAMCleanup": "FLUX Studio VRAM Cleanup Pass-Through",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
