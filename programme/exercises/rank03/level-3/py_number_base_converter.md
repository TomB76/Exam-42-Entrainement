# py_number_base_converter

- **Rank** : 03
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_number_base_converter.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def number_base_converter(number: str, from_base: int, to_base: int) -> str:
```

## Sujet (français)

```text
Écris une fonction qui convertit un nombre d'une base vers une autre.
Prends en charge les bases de 2 à 36 inclus, avec les chiffres 0-9 et les lettres A-Z pour les valeurs 10-35. Renvoie "ERROR" pour les entrées invalides (base, chiffres).
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that converts a number from one base to another.
Support bases from 2 to 36 inclusive.
Use digits 0-9 and letters A-Z for values 10-35.
Return "ERROR" for invalid inputs.
```

</details>

## Exemples

```console
>>> number_base_converter("1010", 2, 10)
"10"
```

```console
>>> number_base_converter("FF", 16, 10)
"255"
```

```console
>>> number_base_converter("255", 10, 16)
"FF"
```

```console
>>> number_base_converter("123", 10, 2)
"1111011"
```

```console
>>> number_base_converter("Z", 36, 10)
"35"
```

```console
>>> number_base_converter("35", 10, 36)
"Z"
```

```console
>>> number_base_converter("123", 1, 10)
"ERROR"
```

```console
>>> number_base_converter("G", 16, 10)
"ERROR"
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
