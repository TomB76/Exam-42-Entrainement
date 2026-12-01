# py_pattern_tracker

- **Rank** : 03
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_pattern_tracker.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def pattern_tracker(text: str) -> int:
```

## Sujet (français)

```text
Écris une fonction qui compte le nombre de paires de chiffres consécutifs valides dans une chaîne. Une paire valide est formée de deux chiffres adjacents dont le second vaut exactement un de plus que le premier. Un 9 suivi d’un 0 n’est PAS une paire valide.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that counts the number of valid consecutive digit pairs
in a string. A valid pair consists of two adjacent digits where the second
digit is exactly one greater than the first.
A 9 followed by a 0 is NOT a valid pair.
```

</details>

## Exemples

```console
>>> pattern_tracker("123")
2
```

```console
>>> pattern_tracker("12a34")
2
```

```console
>>> pattern_tracker("987654321")
0
```

```console
>>> pattern_tracker("01234567")
7
```

```console
>>> pattern_tracker("abc")
0
```

```console
>>> pattern_tracker("1a2b3c4")
0
```

```console
>>> pattern_tracker("112233")
2
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
