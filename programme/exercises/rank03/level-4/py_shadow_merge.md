# py_shadow_merge

- **Rank** : 03
- **Niveau** : 4
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_shadow_merge.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
```

## Sujet (français)

```text
Écris une fonction qui fusionne deux listes triées en une seule liste triée.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that merges two sorted lists into one sorted list.
```

</details>

## Exemples

```console
>>> shadow_merge([1,3,5], [2,4,6])
[1,2,3,4,5,6]
```

```console
>>> shadow_merge([1,2,3], [4,5,6])
[1,2,3,4,5,6]
```

```console
>>> shadow_merge([1], [2,3,4])
[1,2,3,4]
```

```console
>>> shadow_merge([], [1,2,3])
[1,2,3]
```

```console
>>> shadow_merge([1,1,2], [1,3,3])
[1,1,1,2,3,3]
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
