# py_anagram

- **Rank** : 03
- **Niveau** : 4
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_anagram.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def anagram(s1: str, s2: str) -> bool:
```

## Sujet (français)

```text
Écris une fonction qui vérifie si deux chaînes sont des anagrammes. Elles doivent contenir exactement les mêmes lettres avec les mêmes quantités, en ignorant la casse et les espaces.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that checks if two strings are anagrams.
They must contain exactly the same letters with the same quantity,
ignoring case and spaces.
```

</details>

## Exemples

```console
>>> anagram("listen", "silent")
True
```

```console
>>> anagram("Triangle", "Integral")
True
```

```console
>>> anagram("Dormitory", "Dirty Room")
True
```

```console
>>> anagram("hello", "world")
False
```

```console
>>> anagram("", "")
True
```

```console
>>> anagram("abc", "abcc")
False
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
