def inter(s1: str, s2: str) -> str:
    seen = set()
    result = []
    for ch in s1:
        if ch in seen:
            continue
        seen.add(ch)
        if ch in s2:
            result.append(ch)
    return "".join(result)
