def trie_autocomplete(words: list[str], prefix: str) -> list[str]:
    root = {}
    for word in words:
        node = root
        for char in word:
            node = node.setdefault(char, {})
        node['#'] = True
    node = root
    for char in prefix:
        if char not in node:
            return []
        node = node[char]
    result = []

    def walk(current, path):
        if '#' in current:
            result.append(path)
        for char, child in current.items():
            if char != '#':
                walk(child, path + char)

    walk(node, prefix)
    return sorted(result)
