# task_order

- **Rank** : 06
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `task_order.py`
- **Contraintes** : Fonctions interdites : graphlib.TopologicalSorter

## Prototype

```python
def task_order(n: int, prereqs: list[list[int]]) -> list[int]:
```

## Sujet (français)

```text
Il y a `n` tâches numérotées de `0` à `n - 1`. On vous donne un entier `n` et une liste de paires de dépendances `prereqs`, où chaque paire `[a, b]` indique que la tâche `b` doit être terminée avant de pouvoir commencer la tâche `a`.

Écris une fonction `task_order` qui renvoie un ordre valide permettant d'accomplir toutes les tâches.

Exigences :
- Lorsque plusieurs tâches n'ont plus de prérequis et peuvent être choisies en même temps, choisis toujours celle ayant le plus petit indice (ordre lexicographique).
- S'il est impossible de terminer toutes les tâches en raison d'une dépendance circulaire (cycle), renvoie une liste vide `[]`.
- L'utilisation de `graphlib.TopologicalSorter` est interdite.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
There are `n` tasks labeled from `0` to `n - 1`. You are given an integer `n` and a list of dependency pairs `prereqs`, where each pair `[a, b]` indicates that task `b` must be completed before task `a` can be started.

Write a function `task_order` that returns a valid execution order in which all tasks can be finished.

Requirements:
- When multiple tasks have no remaining prerequisites and can be chosen at the same time, always pick the task with the smallest index (lexicographical tie-breaking).
- If it is impossible to finish all tasks due to a circular dependency (cycle), return an empty list `[]`.
- You may not use `graphlib.TopologicalSorter`.
```

</details>

## Exemples

```console
>>> task_order(2, [[1, 0]])
[0, 1]
```

```console
>>> task_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
[0, 1, 2, 3]
```

```console
>>> task_order(2, [[0, 1], [1, 0]])
[]
```

```console
>>> task_order(3, [])
[0, 1, 2]
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
