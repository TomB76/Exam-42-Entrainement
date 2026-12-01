def pack(strs: list[str]) -> str:
    return "".join(f"{len(item)}:{item}" for item in strs)


def unpack(s: str) -> list[str]:
    if s == "":
        return []
    result = []
    index = 0
    while index < len(s):
        colon = s.find(":", index)
        if colon == -1:
            raise ValueError("format invalide")
        length = int(s[index:colon])
        start = colon + 1
        result.append(s[start:start + length])
        index = start + length
    return result
