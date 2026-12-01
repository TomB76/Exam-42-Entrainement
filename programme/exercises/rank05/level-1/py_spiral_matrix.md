# py_spiral_matrix

- **Rank** : 05
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_spiral_matrix.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def generate_spiral(n: int) -> list[list[int]]:
```

## Sujet (français)

```text
Écris une fonction qui génère une matrice 2D `n x n` remplie de nombres de 1 à `n^2` dans l'ordre d'une spirale dans le sens des aiguilles d'une montre.

La spirale commence dans la case en haut à gauche (0, 0) vers la droite, puis vers le bas, la gauche et le haut.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that generates an `n x n` 2D matrix filled with numbers from 1 to `n^2` in clockwise spiral order.

The spiral starts at the top-left cell (0, 0) moving right, then down, then left, then up, continuing inwards.
```

</details>

## Exemples

```console
>>> generate_spiral(3)
[[1, 2, 3], [8, 9, 4], [7, 6, 5]]
```

```console
>>> generate_spiral(1)
[[1]]
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
