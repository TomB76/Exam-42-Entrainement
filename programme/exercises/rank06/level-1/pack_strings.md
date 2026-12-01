# pack_strings

- **Rank** : 06
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `pack_strings.py`
- **Contraintes** : Fonctions interdites : json, pickle, eval

## Prototype

```python
def pack(strs: list[str]) -> str:
def unpack(s: str) -> list[str]:
```

## Sujet (français)

```text
Écris deux fonctions pour sérialiser et désérialiser une liste de chaînes de caractères :

1. `pack(strs: list[str]) -> str` :
Encode une liste de chaînes en une seule chaîne de caractères.

2. `unpack(s: str) -> list[str]` :
Décode la chaîne formatée pour retrouver la liste d'origine.

Pour toute liste de chaînes, l'expression `unpack(pack(strs))` doit être égale à `strs`.
Les chaînes peuvent contenir n'importe quels caractères (chiffres, séparateurs comme `#` ou `:`, espaces, symboles et retours à la ligne) et peuvent être vides.
Une liste vide `[]` et une liste contenant une unique chaîne vide `[""]` doivent être distinguées et restituées correctement.
L'utilisation de `json`, `pickle` ou `eval` est interdite.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write two functions to serialize and deserialize a list of strings:

1. `pack(strs: list[str]) -> str`:
Encodes a list of strings into a single string.

2. `unpack(s: str) -> list[str]`:
Decodes the formatted string back into the original list of strings.

For every valid list of strings, `unpack(pack(strs))` must evaluate to `strs`.
The strings may contain any characters (including digits, delimiters like `#` or `:`, spaces, symbols, and newlines) and may be empty.
An empty list `[]` and a list containing a single empty string `[""]` must be distinguished and reconstructed correctly.
You may not use `json`, `pickle`, or `eval`.
```

</details>

## Exemples

```console
>>> unpack(pack(["hello", "world"]))
["hello", "world"]
```

```console
>>> unpack(pack([]))
[]
```

```console
>>> unpack(pack([""]))
[""]
```

```console
>>> unpack(pack(["42", "exam#net", "level:6"]))
["42", "exam#net", "level:6"]
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
