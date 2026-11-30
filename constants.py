from typing import Final, Dict, List

# Roblox API connection settings
ROBLOX_BASE_URL: Final[str] = "https://apis.roblox.com"
AUTH_HEADER_NAME: Final[str] = "X-ROBLOX-SESSION-ID"

# Automation performance constraints
MAX_RETRIES: Final[int] = 3
REQUEST_TIMEOUT_SECONDS: Final[float] = 10.0
POLLING_INTERVAL: Final[float] = 0.5

# Supported asset categories for automation
SUPPORTED_ASSET_TYPES: Final[List[str]] = [
    "Model",
    "Decal",
    "Audio",
    "MeshPart"
]

# Status codes for task processing
STATUS_MAP: Final[Dict[int, str]] = {
    200: "SUCCESS",
    401: "UNAUTHORIZED",
    403: "FORBIDDEN",
    429: "RATE_LIMITED",
    500: "INTERNAL_SERVER_ERROR"
}

def get_timeout_buffer(multiplier: float = 1.0) -> float:
    """Calculates total request timeout with an optional multiplier.

    Args:
        multiplier: A float to adjust base timeout duration.

    Returns:
        The calculated timeout value as a float.
    """
    return REQUEST_TIMEOUT_SECONDS * multiplier