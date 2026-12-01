def pattern_tracker(text: str) -> int:
    count = 0
    for a, b in zip(text, text[1:]):
        if a.isdigit() and b.isdigit() and int(b) == int(a) + 1:
            count += 1
    return count
