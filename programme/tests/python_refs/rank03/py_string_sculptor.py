def string_sculptor(text: str) -> str:
    out = []
    index = 0
    for ch in text:
        if ch.isalpha():
            out.append(ch.lower() if index % 2 == 0 else ch.upper())
            index += 1
        else:
            out.append(ch)
    return "".join(out)
