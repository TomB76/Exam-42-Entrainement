def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        return "ERROR"
    if number == "":
        return "ERROR"
    negative = number.startswith("-")
    digits = number[1:] if negative else number
    if not digits:
        return "ERROR"
    value = 0
    for ch in digits:
        if ch.isdigit():
            digit = ord(ch) - ord('0')
        elif 'a' <= ch <= 'z':
            digit = ord(ch) - ord('a') + 10
        elif 'A' <= ch <= 'Z':
            digit = ord(ch) - ord('A') + 10
        else:
            return "ERROR"
        if digit >= from_base:
            return "ERROR"
        value = value * from_base + digit
    if value == 0:
        return "0"
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    out = []
    while value:
        out.append(alphabet[value % to_base])
        value //= to_base
    return ("-" if negative else "") + "".join(reversed(out))
