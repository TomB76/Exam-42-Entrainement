def echo_validator(text: str) -> bool:
    cleaned = [c.lower() for c in text if c.isalpha()]
    if not cleaned:
        return False
    return cleaned == cleaned[::-1]
