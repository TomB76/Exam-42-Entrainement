def compress(s: str) -> str:
    if not s:
        return ""
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        count = j - i
        out.append(s[i])
        if count > 1:
            out.append(str(count))
        i = j
    return "".join(out)


def decompress(s: str) -> str:
    out = []
    i = 0
    while i < len(s):
        ch = s[i]
        i += 1
        digits = []
        while i < len(s) and s[i].isdigit():
            digits.append(s[i])
            i += 1
        count = int("".join(digits)) if digits else 1
        out.append(ch * count)
    return "".join(out)
