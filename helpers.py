import os
import json
import logging
from typing import Any, Dict

# Configure logging for automation-tool-25
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger('roblox-automation')

def load_json_config(filepath: str) -> Dict[str, Any]:
    """Loads configuration from a JSON file."""
    if not os.path.exists(filepath):
        logger.error(f'Config file not found: {filepath}')
        return {}
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        logger.error(f'Failed to parse JSON: {e}')
        return {}

def save_json_config(filepath: str, data: Dict[str, Any]) -> bool:
    """Saves data to a JSON file."""
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        logger.error(f'Failed to save JSON: {e}')
        return False

def sanitize_roblox_path(path: str) -> str:
    """Ensures path strings are system-compatible."""
    return os.path.normpath(path).strip()

def get_session_id(user_data: Dict[str, Any]) -> str:
    """Extracts unique session identifier from user object."""
    return user_data.get('session_id', 'unknown_session')