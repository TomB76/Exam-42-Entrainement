# py_hidenp

- **Rank** : 03
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_hidenp.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def hidenp(small: str, big: str) -> bool:
```

## Sujet (français)

```text
Écris une fonction qui vérifie si la chaîne 'small' est une sous-suite (subsequence) de 'big'. Une sous-suite signifie que tous les caractères de 'small' apparaissent dans 'big' dans le même ordre, mais pas nécessairement de manière consécutive. La fonction est sensible à la casse.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that checks if the string 'small' is a subsequence
of 'big'. A subsequence means all characters of 'small' appear in 'big'
in the same order, but not necessarily consecutively.
Function is case-sensitive.
```

</details>

## Exemples

```console
>>> hidenp("abc", "a1b2c3")
True
```

```console
>>> hidenp("ace", "abcde")
True
```

```console
>>> hidenp("aec", "abcde")
False
```

```console
>>> hidenp("", "abc")
True
```

```console
>>> hidenp("abc", "ab")
False
```

```console
>>> hidenp("aaaa", "aaa")
False
```

```console
>>> hidenp("sing","subsequence testing")
True
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
