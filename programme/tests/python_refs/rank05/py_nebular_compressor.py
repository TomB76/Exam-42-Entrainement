def _compress(data: str) -> str:
    out = []
    i = 0
    while i < len(data):
        ch = data[i]
        j = i
        while j < len(data) and data[j] == ch:
            j += 1
        count = j - i
        while count > 9:
            out.append(ch + "9")
            count -= 9
        if count == 1:
            out.append(ch)
        elif count > 1:
            out.append(ch + str(count))
        i = j
    return "".join(out)


def _decompress(data: str) -> str:
    out = []
    i = 0
    while i < len(data):
        ch = data[i]
        i += 1
        digits = []
        while i < len(data) and data[i].isdigit():
            digits.append(data[i])
            i += 1
        count = int("".join(digits)) if digits else 1
        out.append(ch * count)
    return "".join(out)


def py_nebular_compressor(action: str, data: str) -> str:
    if action not in ("compress", "decompress"):
        return "Error"
    if data == "":
        return ""
    if action == "compress":
        return _compress(data)
    return _decompress(data)
