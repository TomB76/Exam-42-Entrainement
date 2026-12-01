def palindrome_partitioner(s: str) -> int:
    n = len(s)
    if n <= 1:
        return 0
    cuts = [0] * n
    for end in range(n):
        cuts[end] = end
        for start in range(end + 1):
            part = s[start:end + 1]
            if part == part[::-1]:
                cuts[end] = 0 if start == 0 else min(cuts[end], cuts[start - 1] + 1)
    return cuts[n - 1]
