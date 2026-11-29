import os
from pathlib import Path
from typing import Dict, Any

# Project settings for automation-tool-25
BASE_DIR = Path(__file__).resolve().parent

DEFAULT_CONFIG: Dict[str, Any] = {
    "roblox_api_timeout": 30,
    "retry_attempts": 3,
    "headless_mode": True,
    "workspace_path": os.path.join(BASE_DIR, "workspace"),
    "logs_path": os.path.join(BASE_DIR, "logs"),
}

def get_config_setting(key: str, default: Any = None) -> Any:
    """Retrieve configuration settings with fallback defaults."""
    return DEFAULT_CONFIG.get(key, default)

def setup_environment() -> None:
    """Initialize necessary file structures for automation."""
    for directory in [DEFAULT_CONFIG["workspace_path"], DEFAULT_CONFIG["logs_path"]]:
        if not os.path.exists(directory):
            os.makedirs(directory)

if __name__ == "__main__":
    setup_environment()