# bridge_finder

- **Rank** : 06
- **Niveau** : 2
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `bridge_finder.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def bridge_finder(graph: dict[int, list[int]]) -> list[tuple[int, int]]:
```

## Sujet (français)

```text
Écrivez une fonction qui trouve tous les ponts (isthmes) dans un graphe non orienté. Un pont est une arête dont la suppression augmente le nombre de composantes connexes du graphe.

La fonction doit :
- Prendre un graphe non orienté sous forme de liste d'adjacence ;
- Retourner tous les ponts sous forme d'une liste de tuples (u, v) où u < v ;
- Retourner les résultats triés par premier élément, puis par second élément ;
- Gérer les graphes vides (retourner une liste vide) ;
- Gérer les graphes sans ponts (retourner une liste vide).
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that finds all bridges in an undirected graph. A bridge is an edge whose removal increases the number of connected components in the graph.

The function should:
- Take an undirected graph as an adjacency list;
- Return all bridges as a list of tuples (u, v) where u < v;
- Return results sorted by first element, then by second element;
- Handle empty graphs (return empty list);
- Handle graphs with no bridges (return empty list).
```

</details>

## Exemples

```console
>>> bridge_finder({0: [1, 2], 1: [0, 2], 2: [0, 1]})
[]
```

```console
>>> bridge_finder({0: [1], 1: [0, 2], 2: [1]})
[(0, 1), (1, 2)]
```

```console
>>> bridge_finder({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: [1]})
[(1, 3)]
```

```console
>>> bridge_finder({})
[]
```

```console
>>> bridge_finder({0: [1], 1: [0]})
[(0, 1)]
```

```console
>>> bridge_finder({0: [1, 2], 1: [0, 2, 3, 4], 2: [0, 1], 3: [1, 4], 4: [1, 3]})
[]
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
