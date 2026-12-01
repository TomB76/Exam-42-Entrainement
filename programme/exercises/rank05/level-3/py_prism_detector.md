# py_prism_detector

- **Rank** : 05
- **Niveau** : 3
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_prism_detector.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def prism_detector(grid: list[str], pattern: str):
```

## Sujet (français)

```text
Écris une fonction qui cherche toutes les occurrences d'un mot cible dans une grille 2D dans les 8 directions.

- Renvoie une liste de tuples `(x, y, code_direction)`.
- Renvoie `[]` si la grille ou le mot est vide.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that searches for all occurrences of a target word pattern within a 2D grid of characters in all 8 cardinal and diagonal directions.

The directions and their codes are:
- (1, 0) -> "H" (Horizontal right)
- (-1, 0) -> "H-" (Horizontal left)
- (0, 1) -> "V" (Vertical down)
- (0, -1) -> "V-" (Vertical up)
- (1, 1) -> "D1" (Diagonal down-right)
- (-1, -1) -> "D1-" (Diagonal up-left)
- (-1, 1) -> "D2" (Diagonal up-right)
- (1, -1) -> "D2-" (Diagonal down-left)

The function should:
- Take a grid of strings `grid` and a target string `pattern`.
- Return a list of tuples `(x, y, direction_code)` for each match, where `x` is the column index and `y` is the row index of the first character.
- Return an empty list `[]` if either `grid` or `pattern` is empty.
```

</details>

## Exemples

```console
>>> prism_detector(["CAT", "A..", "T.."], "CAT")
[(0, 0, "H"), (0, 0, "V")]
```

```console
>>> prism_detector([], "CAT")
[]
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
