# py_palindrome_partitioner

- **Rank** : 04
- **Niveau** : 3
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_palindrome_partitioner.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def palindrome_partitioner(s: str) -> int:
```

## Sujet (français)

```text
Étant donné une chaîne s, trouve le nombre minimum de découpes nécessaires pour la partitionner de manière à ce que chaque sous-chaîne résultante soit un palindrome.

- Renvoie le nombre minimum de découpes (un entier)
- Une chaîne de longueur 1 nécessite 0 découpe
- Une chaîne vide nécessite 0 découpe
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Given a string `s`, find the minimum number of cuts needed to partition it such that every resulting substring is a palindrome.

A cut divides the string between two characters. With `c` cuts, the string is split into `c + 1` substrings. We want the minimum number of cuts `c` such that all parts are palindromes.

Return this minimum number of cuts (an integer).

Constraints:
- An empty string or a string of length 1 is already a palindrome -> 0 cuts.
- If the entire string is already a palindrome -> 0 cuts.
- In the worst case (all characters are distinct), the result is len(s) - 1 cuts.
```

</details>

## Exemples

```console
>>> palindrome_partitioner("aab")
1
```

```console
>>> palindrome_partitioner("aba")
0
```

```console
>>> palindrome_partitioner("abc")
2
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
