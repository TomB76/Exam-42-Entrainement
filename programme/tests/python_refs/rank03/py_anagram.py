def anagram(s1: str, s2: str) -> bool:
    a = [c.lower() for c in s1 if c != " "]
    b = [c.lower() for c in s2 if c != " "]
    return sorted(a) == sorted(b)
