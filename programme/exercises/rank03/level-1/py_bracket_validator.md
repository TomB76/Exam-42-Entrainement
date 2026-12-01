# py_bracket_validator

- **Rank** : 03
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_bracket_validator.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def bracket_validator(s: str) -> bool:
```

## Sujet (français)

```text
Écris une fonction qui vérifie si les parenthèses d’une chaîne sont correctement appariées et imbriquées.
Prends en charge trois types : (), [], {}.

La fonction doit :
- Retourner True si toutes les parenthèses sont correctement appariées
- Retourner True pour les chaînes sans aucune parenthèse
- Retourner False si elles ne correspondent pas ou sont mal imbriquées
- Ignorer les caractères qui ne sont pas des parenthèses
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that checks if the brackets in a string are valid.

A string is valid if every opening bracket has a matching closing bracket
in the correct order.

Allowed brackets: (), [], {}
```

</details>

## Exemples

```console
>>> bracket_validator("()")
True
```

```console
>>> bracket_validator("()[]{}")
True
```

```console
>>> bracket_validator("(]")
False
```

```console
>>> bracket_validator("([)]")
False
```

```console
>>> bracket_validator("{[]}")
True
```

```console
>>> bracket_validator("hello(world)")
True
```

```console
>>> bracket_validator("((())")
False
```

```console
>>> bracket_validator("")
True
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
