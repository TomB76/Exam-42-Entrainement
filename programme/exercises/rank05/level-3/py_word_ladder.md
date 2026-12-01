# py_word_ladder

- **Rank** : 05
- **Niveau** : 3
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_word_ladder.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def word_ladder(start: str, end: str, sentence: list[str]) -> int:
```

## Sujet (français)

```text
Écris une fonction qui calcule la longueur de la séquence de transformation la plus courte d'un mot de départ à un mot de fin.

- Renvoie le nombre de mots dans l'échelle la plus courte.
- Renvoie 0 si aucune transformation n'est possible.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that computes the length of the shortest transformation sequence from a `start` word to an `end` word using a dictionary list of allowed words `sentence`.

Each transformation step must change exactly one single character. All intermediate words must exist in `sentence`.

The function should:
- Return the total number of words in the shortest ladder (including `start` and `end`).
- Return 0 if no transformation sequence is possible.
```

</details>

## Exemples

```console
>>> word_ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
5
```

```console
>>> word_ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"])
0
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
