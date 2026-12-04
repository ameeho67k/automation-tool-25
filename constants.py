import os

# Roblox API endpoints and interaction constants
BASE_URL = "https://roblox.com"
API_VERSION = "v1"

# Timeout and connection configuration
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3
RETRY_DELAY = 2

# Directory and file path definitions
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Automation control limits
MAX_CONCURRENT_TASKS = 5
POLLING_INTERVAL = 0.5

# Roblox specific headers for requests
HEADERS = {
    "User-Agent": "AutomationTool25/1.0",
    "Content-Type": "application/json",
    "Accept": "application/json"
}