import json
import base64

def decode_roblox_data(raw_data: str) -> dict:
    """
    Decodes base64 encoded Roblox JSON strings typically found in
    data stores or external API payloads.
    """
    try:
        if not raw_data:
            return {}
        
        decoded_bytes = base64.b64decode(raw_data)
        return json.loads(decoded_bytes.decode('utf-8'))
    except (ValueError, json.JSONDecodeError, base64.binascii.Error) as e:
        return {"error": "invalid_data_format", "details": str(e)}

def prepare_roblox_payload(data: dict) -> str:
    """
    Serializes python dictionaries into base64 encoded JSON strings
    compatible with Roblox HTTP services.
    """
    try:
        json_str = json.dumps(data)
        return base64.b64encode(json_str.encode('utf-8')).decode('utf-8')
    except (TypeError, ValueError):
        return ""

def sanitize_roblox_key(key: str) -> str:
    """
    Ensures data store keys conform to alphanumeric restrictions.
    """
    return "".join(c for c in key if c.isalnum())

if __name__ == "__main__":
    test_payload = {"coins": 100, "items": ["sword", "shield"]}
    encoded = prepare_roblox_payload(test_payload)
    decoded = decode_roblox_data(encoded)
    print(f"Encoded: {encoded}")
    print(f"Decoded: {decoded}")