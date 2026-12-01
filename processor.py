import time
import random
import logging
from typing import Callable, Any, Optional

logger = logging.getLogger(__name__)

def with_retry(func: Callable, retries: int = 3, delay: float = 1.0, backoff: float = 2.0) -> Any:
    """
    Executes a network-dependent function with exponential backoff.
    Designed for roblox api rate limiting or connectivity spikes.
    """
    attempt = 0
    current_delay = delay

    while attempt < retries:
        try:
            return func()
        except (ConnectionError, TimeoutError) as e:
            attempt += 1
            if attempt >= retries:
                logger.error(f"Max retries reached for operation. Last error: {e}")
                raise
            
            sleep_time = current_delay + random.uniform(0, 0.1)
            logger.warning(f"Retry {attempt}/{retries} after {sleep_time:.2f}s due to: {e}")
            time.sleep(sleep_time)
            current_delay *= backoff
            
    return None

class RobloxDataProcessor:
    def __init__(self, api_client: Any):
        self.client = api_client

    def fetch_user_data(self, user_id: int) -> dict:
        return with_retry(lambda: self.client.get_user(user_id))

    def submit_game_update(self, game_id: int, payload: dict) -> bool:
        return with_retry(lambda: self.client.post_update(game_id, payload))