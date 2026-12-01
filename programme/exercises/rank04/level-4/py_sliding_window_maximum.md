# py_sliding_window_maximum

- **Rank** : 04
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_sliding_window_maximum.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
```

## Sujet (français)

```text
Écris une fonction qui trouve l'élément maximal dans chaque fenêtre glissante de taille k dans un tableau. Renvoyez une liste des maximums pour chaque position de la fenêtre.

La fonction doit :
- Faire glisser une fenêtre de taille k à travers le tableau
- Trouver l'élément maximal dans chaque position de la fenêtre
- Renvoyer une liste des valeurs maximales
- Gérer les cas limites (tableau vide, k <= 0, k > longueur du tableau)
- Renvoyer une liste vide pour les entrées invalides
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that finds the maximum element in each sliding window of size k in an array. Return a list of maximums for each window position.

The function should:
- Slide a window of size k through the array
- Find the maximum element in each window position
- Return a list of maximum values
- Handle edge cases (empty array, k <= 0, k > array length)
- Return empty list for invalid inputs
```

</details>

## Exemples

```console
>>> sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3)
[3, 3, 5, 5, 6, 7]
```

```console
>>> sliding_window_maximum([1, 2, 3, 4, 5], 2)
[2, 3, 4, 5]
```

```console
>>> sliding_window_maximum([5, 4, 3, 2, 1], 1)
[5, 4, 3, 2, 1]
```

```console
>>> sliding_window_maximum([1, 2, 3], 3)
[3]
```

```console
>>> sliding_window_maximum([1, 2, 3], 4)
[]
```

```console
>>> sliding_window_maximum([], 2)
[]
```

```console
>>> sliding_window_maximum([1, 2, 3], 0)
[]
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
