# redundant_link

- **Rank** : 06
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `redundant_link.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def redundant_link(edges: list[list[int]]) -> list[int]:
```

## Sujet (français)

```text
Un arbre est un graphe non orienté connexe sans cycle.

On vous donne un graphe non orienté qui était initialement un arbre à `n` nœuds étiquetés de `1` à `n`, auquel une arête supplémentaire a été ajoutée. Le graphe contient donc exactement un cycle.

Le graphe est représenté par une liste `edges` de longueur `n`, où chaque élément `edges[i] = [u, v]` représente une arête entre les sommets `u` et `v`.

Écris une fonction `redundant_link` qui renvoie une arête pouvant être retirée pour que le graphe redevienne un arbre de `n` nœuds.
S'il existe plusieurs réponses possibles, renvoie l'arête qui apparaît en dernier dans la liste `edges`.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
A tree is an undirected connected graph with no cycles.

You are given an undirected graph that started as a tree with `n` nodes labeled from `1` to `n`, but one extra edge was added. As a result, the graph contains exactly one cycle.

The graph is represented by an array `edges` of length `n`, where `edges[i] = [u, v]` represents an edge between vertices `u` and `v`.

Write a function `redundant_link` that returns an edge that can be removed so that the resulting graph is a tree of `n` nodes.
If there are multiple answers, return the edge that appears last in the given `edges` list.
```

</details>

## Exemples

```console
>>> redundant_link([[1, 2], [1, 3], [2, 3]])
[2, 3]
```

```console
>>> redundant_link([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]])
[1, 4]
```

```console
>>> redundant_link([[1, 4], [3, 4], [1, 3], [1, 2], [4, 5]])
[1, 3]
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
