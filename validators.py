import functools
from typing import Any, Callable, Dict

# Cache for roblox asset validation results
_validation_cache: Dict[str, bool] = {}

def memoize_validation(func: Callable) -> Callable:
    """Decorator to cache expensive validation checks."""
    @functools.wraps(func)
    def wrapper(asset_id: str, *args, **kwargs) -> bool:
        if asset_id not in _validation_cache:
            _validation_cache[asset_id] = func(asset_id, *args, **kwargs)
        return _validation_cache[asset_id]
    return wrapper

@memoize_validation
def is_valid_asset_id(asset_id: str) -> bool:
    """Validate numeric format for Roblox asset strings."""
    if not isinstance(asset_id, str):
        return False
    return asset_id.isdigit() and len(asset_id) >= 8

def batch_validate_assets(asset_list: list[str]) -> list[str]:
    """Filters list using memoized validator for speed."""
    return [aid for aid in asset_list if is_valid_asset_id(aid)]

def clear_cache() -> None:
    """Manual memory management for validation cache."""
    _validation_cache.clear()