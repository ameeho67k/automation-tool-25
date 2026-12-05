import logging

# Configure logger for automation-tool-25
logger = logging.getLogger('automation-tool-25')

def validate_input(data: dict) -> bool:
    """Validates dictionary input for Roblox automation sequences."""
    required_fields = ['user_id', 'action_type', 'duration']
    
    # Verify all mandatory keys exist
    if not all(field in data for field in required_fields):
        logger.error(f"missing required keys in payload: {data.keys()}")
        return False

    # Type validation for roblox specific constraints
    if not isinstance(data['user_id'], int) or data['user_id'] <= 0:
        logger.error(f"invalid user_id format: {data['user_id']}")
        return False

    if data['action_type'] not in ['click', 'move', 'teleport']:
        logger.error(f"unsupported action type: {data['action_type']}")
        return False

    if not isinstance(data['duration'], (int, float)) or data['duration'] < 0:
        logger.error(f"negative or non-numeric duration: {data['duration']}")
        return False

    return True

def process_loop(queue):
    """Main loop integration with input validation"""
    for entry in queue:
        if validate_input(entry):
            # Proceed with automated roblox operation
            logger.info(f"executing {entry['action_type']} for user {entry['user_id']}")
        else:
            logger.warning("skipping malformed input packet")