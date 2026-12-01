# py_island_matrix_counter

- **Rank** : 05
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_island_matrix_counter.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def island_matrix_counter(matrix: list[list[str]]) -> int:
```

## Sujet (français)

```text
Écris une fonction `island_matrix_counter(matrix)` qui renvoie le nombre total d'îles dans une matrice 2D contenant des valeurs "1" et "0".

- Une île est un groupe de cases "1" connectées horizontalement ou verticalement (les diagonales ne comptent pas).
- Renvoie 0 si la matrice est vide.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function island_matrix_counter(matrix) that receives a 2D matrix containing "1" and "0" string values and returns the total number of islands.

An island is a group of connected "1" cells. Cells are considered connected only when they are directly adjacent horizontally (left, right) or vertically (up, down). Diagonal cells do not count as connected.

Requirements:
- "1" represents land.
- "0" represents water.
- Count each separate island exactly once.
- An empty matrix (or matrix with no rows) should return 0.
- DFS/BFS traversal or matrix mutation can be used to explore each complete island.
```

</details>

## Exemples

```console
>>> island_matrix_counter([["1", "1", "1", "1", "0"], ["1", "1", "1", "0", "0"], ["1", "1", "1", "1", "0"], ["0", "0", "0", "0", "0"]])
1
```

```console
>>> island_matrix_counter([["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]])
3
```

```console
>>> island_matrix_counter([])
0
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
