# py_merge_sorted_lists

- **Rank** : 04
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_merge_sorted_lists.py`
- **Contraintes** : Fonctions interdites : sorted(), .sort(), heapq.merge()

## Prototype

```python
def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
```

## Sujet (français)

```text
Écris une fonction qui fusionne plusieurs listes triées en une seule liste triée de manière efficace.

La fonction doit :
- Prendre en entrée une liste de listes d'entiers triées
- Renvoyer une seule liste fusionnée par ordre croissant
- Conserver tous les doublons dans le résultat final
- Gérer correctement les listes vides et les entrées vides
- Maintenir une efficacité optimale pour les grands volumes de données
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that merges multiple sorted lists into one sorted list while maintaining the sort order efficiently.

The function should:
- Take a list of sorted integer lists as input
- Return a single merged list in ascending order
- Preserve all duplicate elements in the final result
- Handle empty lists and empty input gracefully
- Maintain optimal efficiency for large inputs

Rules:
- All input lists are guaranteed to be sorted in ascending order
- Empty lists should be ignored during merging
- Return empty list if no valid input is provided
- Preserve duplicates across different lists
- Handle negative numbers correctly

Edge cases to handle:
- Empty input list: return empty list
- Lists containing only empty lists: return empty list
- Single list input: return copy of that list
- All duplicate elements: preserve all instances
- Negative numbers: handle correctly in sort order
```

</details>

## Exemples

```console
>>> merge_sorted_lists([[1, 3, 5], [2, 4, 6]])
[1, 2, 3, 4, 5, 6]
```

```console
>>> merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]])
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

```console
>>> merge_sorted_lists([[5], [1, 3], [2, 4]])
[1, 2, 3, 4, 5]
```

```console
>>> merge_sorted_lists([[1, 1, 2], [2, 3, 3]])
[1, 1, 2, 2, 3, 3]
```

```console
>>> merge_sorted_lists([[], [1, 2, 3]])
[1, 2, 3]
```

```console
>>> merge_sorted_lists([[]])
[]
```

```console
>>> merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]])
[-5, -3, -1, 0, 2, 4]
```

```console
>>> merge_sorted_lists([[10], [10], [10]])
[10, 10, 10]
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
