# py_list_intersection_finder

- **Rank** : 04
- **Niveau** : 2
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_list_intersection_finder.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def list_intersection_finder(lists: list[list[int]]) -> list[int]:
```

## Sujet (français)

```text
Écris une fonction qui trouve l'intersection de plusieurs listes triées. Renvoyez une nouvelle liste contenant les éléments qui apparaissent dans TOUTES les listes d'entrée, dans l'ordre trié.

La fonction doit :
- Renvoyer les éléments qui apparaissent dans TOUTES les listes
- Le résultat doit être trié par ordre croissant
- Supprimer les doublons du résultat
- Gérer proprement les entrées vides ou les listes vides
- Si une liste est vide, l'intersection est vide
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that finds the intersection of multiple sorted lists.
Return a new list containing elements that appear in ALL input lists, in sorted order.

The function should:
- Return elements that appear in ALL lists
- Result should be sorted in ascending order
- Remove duplicates from the result
- Handle empty input or empty lists gracefully
- If any list is empty, the intersection is empty
```

</details>

## Exemples

```console
>>> list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]])
[2, 3]
```

```console
>>> list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]])
[4]
```

```console
>>> list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]])
[1, 2, 3]
```

```console
>>> list_intersection_finder([[1, 2, 3], [4, 5, 6]])
[]
```

```console
>>> list_intersection_finder([])
[]
```

```console
>>> list_intersection_finder([[1, 2, 3], []])
[]
```

```console
>>> list_intersection_finder([[5]])
[5]
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
