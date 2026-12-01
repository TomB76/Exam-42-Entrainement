# py_constellation_mapper

- **Rank** : 04
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_constellation_mapper.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
```

## Sujet (français)

```text
Écris une fonction qui projette une constellation d'étoiles sur une grille et renvoie sa représentation visuelle sous forme de liste de chaînes.

La fonction doit :
- Prendre une liste de coordonnées d'étoiles sous forme de tuples (ligne, colonne) et la taille de la grille sous forme d'entier
- Renvoyer une liste de chaînes représentant la grille
- Les étoiles sont représentées par '*' et les espaces vides par '.'
- Les coordonnées de la grille commencent à (0, 0) en haut à gauche
- Ignorer les coordonnées en dehors des limites de la grille
- Gérer les doublons de coordonnées (l'étoile n'apparaît qu'une seule fois)
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that maps a constellation of stars onto a grid and returns the visual representation as a list of strings.

The function should:
- Take a list of star coordinates as tuples (row, col) and grid size as integer
- Return a list of strings representing the grid
- Stars are represented by '*' and empty spaces by '.'
- Grid coordinates start from (0, 0) at top-left
- Ignore coordinates outside the grid boundaries
- Handle duplicate coordinates (star appears only once)
```

</details>

## Exemples

```console
>>> constellation_mapper([(0, 0), (1, 1), (2, 2)], 3)
['*..', '.*.', '..*']
```

```console
>>> constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3)
['.*.', '***', '.*.']
```

```console
>>> constellation_mapper([], 2)
['..', '..']
```

```console
>>> constellation_mapper([(0, 0), (0, 0), (1, 1)], 2)
['*.', '.*']
```

```console
>>> constellation_mapper([(0, 0), (5, 5)], 3)
['*..', '...', '...']
```

```console
>>> constellation_mapper([(1, 0), (1, 1), (1, 2)], 3)
['...', '***', '...']
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
