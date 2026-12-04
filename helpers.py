import functools
import time
from typing import Callable, Any

# Cache for roblox-specific API response throughput
_response_cache = {}

def memoize_with_expiry(ttl: int = 300):
    """Decorator to cache function results for a set duration."""
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (func.__name__, args, frozenset(kwargs.items()))
            now = time.time()
            
            if key in _response_cache:
                result, timestamp = _response_cache[key]
                if now - timestamp < ttl:
                    return result
            
            result = func(*args, **kwargs)
            _response_cache[key] = (result, now)
            return result
        return wrapper
    return decorator

def batch_process_entities(entities: list, batch_size: int = 50):
    """Generator to yield chunks for optimized memory usage."""
    for i in range(0, len(entities), batch_size):
        yield entities[i:i + batch_size]

def clear_cache():
    """Manual memory management for stale API response data."""
    _response_cache.clear()