# py_compress_decompress

- **Rank** : 05
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_compress_decompress.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def compress(s: str) -> str:
```

## Sujet (français)

```text
Écris deux fonctions : `compress` et `decompress`.

`compress(s: str) -> str` :
- Compresse les caractères consécutifs répétés en ajoutant leur nombre après le caractère.
- Omets le nombre '1' pour un caractère unique.
- Renvoie une chaîne vide si l'entrée est vide.

`decompress(s: str) -> str` :
- Décompresse une chaîne compressée vers sa forme initiale.
- Gère les nombres à plusieurs chiffres (ex. "a12" -> 12 'a').
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write two functions: `compress` and `decompress`.

`compress(s: str) -> str`:
- Takes a string and compresses consecutive repeated characters by appending the count after the character.
- If a character appears only once consecutively, omit the number '1'.
- If the input string is empty, return an empty string.

`decompress(s: str) -> str`:
- Takes a compressed string and expands it back to its uncompressed form.
- Handles multi-digit counts (e.g., "a12" -> 12 'a's).
- If no count follows a character, it counts as 1.
```

</details>

## Exemples

```console
>>> compress("aabcccccaaa")
"a2bc5a3"
```

```console
>>> decompress("a2bc5a3")
"aabcccccaaa"
```

```console
>>> compress("")
""
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
