# py_string_sculptor

- **Rank** : 03
- **Niveau** : 5
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_string_sculptor.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def string_sculptor(text: str) -> str:
```

## Sujet (français)

```text
Écris une fonction qui transforme une chaîne en alternant la casse des seuls caractères alphabétiques. Les autres caractères restent inchangés et ne comptent pas pour l’alternance. Le premier caractère alphabétique doit être en minuscule, le second en majuscule, le troisième en minuscule, etc.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that transforms a string by alternating the case of
alphabetic characters only.
Non-alphabetic characters remain unchanged and are NOT counted in the
alternation index.
The first alphabetic character should be lowercase, the second uppercase, etc.
```

</details>

## Exemples

```console
>>> string_sculptor("hello")
"hElLo"
```

```console
>>> string_sculptor("Hello World")
"hElLo WoRlD"
```

```console
>>> string_sculptor("   hello   ")
"   hElLo   "
```

```console
>>> string_sculptor("abc123def")
"aBc123DeF"
```

```console
>>> string_sculptor("Python3.9!")
"pYtHoN3.9!"
```

```console
>>> string_sculptor("")
""
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
