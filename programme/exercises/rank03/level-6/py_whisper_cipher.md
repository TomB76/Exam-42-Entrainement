# py_whisper_cipher

- **Rank** : 03
- **Niveau** : 6
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_whisper_cipher.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def whisper_cipher(text: str, shift: int) -> str:
```

## Sujet (français)

```text
Écris une fonction qui réalise un chiffrement simple en décalant les lettres d’une chaîne d’un montant donné. Les caractères non alphabétiques restent inchangés.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that creates a Caesar cipher by shifting letters in a
string by a given amount.
Non-alphabetic characters should remain unchanged.
The shift can be negative (shift left).
```

</details>

## Exemples

```console
>>> whisper_cipher("hello", 3)
"khoor"
```

```console
>>> whisper_cipher("Hello World!", 1)
"Ifmmp Xpsme!"
```

```console
>>> whisper_cipher("xyz", 3)
"abc"
```

```console
>>> whisper_cipher("ABC123def", 5)
"FGH123ijk"
```

```console
>>> whisper_cipher("", 10)
""
```

```console
>>> whisper_cipher("abc", -3)
"xyz"
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
