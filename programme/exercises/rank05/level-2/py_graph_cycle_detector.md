# py_graph_cycle_detector

- **Rank** : 05
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_graph_cycle_detector.py`
- **Contraintes** : Fonctions interdites : graphlib.TopologicalSorter

## Prototype

```python
def py_graph_cycle_detector(graph: dict[int, list[int]]) -> bool:
```

## Sujet (français)

```text
Écris une fonction qui détermine si un graphe orienté contient au moins un cycle.

La fonction prend un dictionnaire représentant une liste d'adjacence.
- Renvoie True si le graphe contient un cycle.
- Renvoie False si le graphe est acyclique ou vide.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that determines whether a directed graph contains at least one cycle.

The function takes a dictionary representing an adjacency list where keys are integer node IDs and values are lists of integer neighbor node IDs.

The function should:
- Return True if the directed graph contains a cycle.
- Return False if the graph is acyclic or if the input graph dictionary is empty.
- Correctly handle graphs with multiple disconnected components.
```

</details>

## Exemples

```console
>>> py_graph_cycle_detector({0: [1], 1: [2], 2: [0]})
True
```

```console
>>> py_graph_cycle_detector({0: [1], 1: [2], 2: []})
False
```

```console
>>> py_graph_cycle_detector({})
False
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
