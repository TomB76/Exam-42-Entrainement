# py_echo_validator

- **Rank** : 03
- **Niveau** : 2
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_echo_validator.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def echo_validator(text: str) -> bool:
```

## Sujet (français)

```text
Écris une fonction qui vérifie si une chaîne est un palindrome, en ignorant espaces et casse, et en ne considérant que les caractères alphabétiques pour la comparaison.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that checks if a string is a palindrome,
ignoring spaces and case, only consider alphabetic characters
for the comparison.
```

</details>

## Exemples

```console
>>> echo_validator("racecar")
True
```

```console
>>> echo_validator("A man a plan a canal Panama")
True
```

```console
>>> echo_validator("race a car")
False
```

```console
>>> echo_validator("Was it a car or a cat I saw")
True
```

```console
>>> echo_validator("hello")
False
```

```console
>>> echo_validator("Madam Im Adam")
True
```

```console
>>> echo_validator("madam")
True
```

```console
>>> echo_validator("Able was I ere I saw Elba")
True
```

```console
>>> echo_validator("")
False
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
