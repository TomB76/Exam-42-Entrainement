# py_string_permutation_checker

- **Rank** : 03
- **Niveau** : 4
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_string_permutation_checker.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def string_permutation_checker(s1: str, s2: str) -> bool:
```

## Sujet (français)

```text
Écris une fonction qui détermine si deux chaînes sont des permutations l’une de l’autre.
Deux chaînes sont des permutations si elles contiennent les mêmes caractères avec les mêmes fréquences.

La fonction doit :
- Vérifier que les deux chaînes contiennent exactement les mêmes caractères
- Compter les fréquences (sensible à la casse)
- Retourner True si ce sont des permutations, sinon False
- Gérer les chaînes vides (deux chaînes vides sont des permutations)
- Traiter espaces et ponctuation comme des caractères normaux
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that determines if two strings are permutations of each other.
Case sensitive. Whitespace and punctuation count as regular characters.
Empty strings are permutations of each other.
```

</details>

## Exemples

```console
>>> string_permutation_checker("abc", "bca")
True
```

```console
>>> string_permutation_checker("abc", "def")
False
```

```console
>>> string_permutation_checker("listen", "silent")
True
```

```console
>>> string_permutation_checker("hello", "bello")
False
```

```console
>>> string_permutation_checker("", "")
True
```

```console
>>> string_permutation_checker("a", "")
False
```

```console
>>> string_permutation_checker("Abc", "abc")
False
```

```console
>>> string_permutation_checker("a gentleman","elegant man")
True
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
