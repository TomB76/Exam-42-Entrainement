# py_array_rotation_detector

- **Rank** : 04
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_array_rotation_detector.py`
- **Contraintes** : Fonctions interdites : collections.deque.rotate()

## Prototype

```python
def array_rotation_detector(arr1: list, arr2: list) -> bool:
```

## Sujet (français)

```text
Écris une fonction Python qui prend deux listes (tableaux) en paramètres et détermine si la deuxième liste est une rotation de la première (à gauche ou à droite).

Une rotation signifie que les éléments sont décalés de manière circulaire. Par exemple, décaler [1, 2, 3] vers la droite d'une position donne [3, 1, 2].

La fonction doit renvoyer True si arr2 est une rotation de arr1, et False sinon.
Si les tableaux ont des longueurs différentes, ils ne peuvent pas être des rotations l'un de l'autre.
Deux tableaux vides sont considérés comme des rotations l'un de l'autre.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a Python function that takes two lists (arrays) as parameters and determines if the second list is a rotation of the first list (left or right).

A rotation means that the elements are shifted circularly. For example, shifting [1, 2, 3] to the right by one position results in [3, 1, 2].

The function must return True if arr2 is a rotation of arr1, and False otherwise.
If the arrays have different lengths, they cannot be rotations of each other.
Two empty arrays are considered rotations of each other.
```

</details>

## Exemples

```console
>>> array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3])
True
```

```console
>>> array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4])
True
```

```console
>>> array_rotation_detector([1, 2, 3], [3, 2, 1])
False
```

```console
>>> array_rotation_detector([1, 2], [1, 2, 3])
False
```

```console
>>> array_rotation_detector([], [])
True
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
