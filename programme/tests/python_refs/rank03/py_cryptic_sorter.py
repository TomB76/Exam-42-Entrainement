def _vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")


def _key(s):
    return (len(s), s.lower(), _vowels(s))


def cryptic_sorter(strings: list[str]) -> list[str]:
    result = list(strings)
    i = 1
    while i < len(result):
        current = result[i]
        j = i - 1
        while j >= 0 and _key(result[j]) > _key(current):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
        i += 1
    return result
