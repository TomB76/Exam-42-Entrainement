# py_inter

- **Rank** : 03
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_inter.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def inter(s1: str, s2: str) -> str:
```

## Sujet (français)

```text
Écris une fonction qui renvoie une chaîne contenant les caractères qui apparaissent dans les deux chaînes, sans répétition. Les caractères sont ajoutés dans l'ordre où ils apparaissent dans la première chaîne.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that returns a string with the characters that appear
in both strings, without repetitions. Characters are added in the order
they appear in the first string.
```

</details>

## Exemples

```console
>>> inter("hello", "world")
"lo"
```

```console
>>> inter("banana", "band")
"ban"
```

```console
>>> inter("abcabc", "bc")
"bc"
```

```console
>>> inter("abc", "xyz")
""
```

```console
>>> inter("", "abc")
""
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
