import json
import base64
from typing import Any, Dict, Optional

def encode_roblox_data(data: Any) -> str:
    """Serializes Python objects for Roblox HTTP compatibility."""
    try:
        json_string = json.dumps(data)
        return base64.b64encode(json_string.encode('utf-8')).decode('utf-8')
    except (TypeError, ValueError) as e:
        print(f"Data encoding failure: {e}")
        return ""

def decode_roblox_data(payload: str) -> Optional[Dict[str, Any]]:
    """Deserializes base64 encoded JSON from Roblox endpoints."""
    try:
        decoded_bytes = base64.b64decode(payload)
        return json.loads(decoded_bytes.decode('utf-8'))
    except Exception as e:
        print(f"Data decoding error: {e}")
        return None

def validate_player_id(player_id: Any) -> bool:
    """Checks if player ID format is valid integer string."""
    try:
        uid = int(player_id)
        return uid > 0
    except (ValueError, TypeError):
        return False

def format_roblox_endpoint(base_url: str, endpoint: str) -> str:
    """Constructs robust URI strings for API calls."""
    clean_base = base_url.rstrip('/')
    clean_endpoint = endpoint.lstrip('/')
    return f"{clean_base}/{clean_endpoint}"