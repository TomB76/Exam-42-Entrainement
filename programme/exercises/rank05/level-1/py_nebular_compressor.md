# py_nebular_compressor

- **Rank** : 05
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_nebular_compressor.py`
- **Contraintes** : Sujet non vérifié par la communauté

## Prototype

```python
def py_nebular_compressor(action: str, data: str) -> str:
```

## Sujet (français)

```text
Écrivez une fonction qui compresse ou décompresse une chaîne de caractères par codage par plages (RLE).

L'argument `action` doit être `"compress"` ou `"decompress"`, et `data` est la chaîne à traiter :
- Retourne `"Error"` si `action` n'est ni `"compress"` ni `"decompress"`.
- Retourne `""` si `data` est une chaîne vide.
- Lors de la compression, les caractères identiques consécutifs sont remplacés par le caractère suivi du nombre d'occurrences (sans le chiffre `1` s'il n'apparaît qu'une fois).
- La compression regroupe au maximum 9 caractères par bloc (ex. : `"aaaaaaaaaaaaa"` devient `"a9a4"`).
- Lors de la décompression, réétendez les blocs compressés vers la chaîne d'origine.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that compresses or decompresses a string using run-length encoding.

The `action` argument must be `"compress"` or `"decompress"`, and `data` is the string to process:
- Return `"Error"` if `action` is neither `"compress"` nor `"decompress"`.
- Return `""` if `data` is an empty string.
- When compressing, consecutive repeated characters are replaced by the character followed by the count (omit the count if the character appears only once consecutively).
- Compression stacks a maximum of 9 characters per chunk (e.g., 13 `'a'`s `"aaaaaaaaaaaaa"` becomes `"a9a4"`).
- When decompressing, expand compressed chunks back to the original string.
```

</details>

## Exemples

```console
>>> py_nebular_compressor("compress", "abc")
"abc"
```

```console
>>> py_nebular_compressor("compress", "aabcccccaaa")
"a2bc5a3"
```

```console
>>> py_nebular_compressor("compress", "aaaaaaaaaaaaa")
"a9a4"
```

```console
>>> py_nebular_compressor("decompress", "a2bc5a3")
"aabcccccaaa"
```

```console
>>> py_nebular_compressor("decompress", "a9a4")
"aaaaaaaaaaaaa"
```

```console
>>> py_nebular_compressor("compress", "")
""
```

```console
>>> py_nebular_compressor("decompress", "")
""
```

```console
>>> py_nebular_compressor("invalid", "abc")
"Error"
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
