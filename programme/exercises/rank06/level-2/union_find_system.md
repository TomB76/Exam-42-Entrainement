# union_find_system

- **Rank** : 06
- **Niveau** : 2
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `union_find_system.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
class UnionFind:
    def __init__(self, n: int):
    def find(self, x: int) -> int:
    def union(self, x: int, y: int) -> bool:
    def connected(self, x: int, y: int) -> bool:
```

## Sujet (français)

```text
Écris une classe nommée `UnionFind` qui implémente une structure de données d'ensembles disjoints (DSU) avec compression de chemin et union par rang.

La classe doit fournir les méthodes suivantes :

1. `__init__(self, n: int)` :
Initialise `n` éléments (de 0 à n - 1), où chaque élément appartient initialement à son propre ensemble (chaque élément est son propre parent et son rang vaut 0).

2. `find(self, x: int) -> int` :
Trouve et renvoie le représentant (la racine) de l'ensemble contenant l'élément `x`. Implémente la compression de chemin pour que chaque nœud traversé pointe directement vers la racine.

3. `union(self, x: int, y: int) -> bool` :
Fusionne l'ensemble contenant `x` avec celui contenant `y` en utilisant l'union par rang (l'arbre de plus petit rang est rattaché sous la racine de plus grand rang ; si les rangs sont égaux, le rang de la nouvelle racine est incrémenté).
Renvoie `True` si `x` et `y` étaient dans des ensembles différents et ont été fusionnés.
Renvoie `False` si `x` et `y` étaient déjà dans le même ensemble.

4. `connected(self, x: int, y: int) -> bool` :
Renvoie `True` si `x` et `y` appartiennent au même ensemble, et `False` sinon.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a class named `UnionFind` that implements a Disjoint Set Union (DSU) data structure with path compression and union by rank optimizations.

The class must provide the following methods:

1. `__init__(self, n: int)`:
Initializes `n` elements (from 0 to n - 1), where each element initially belongs to its own separate set (parent is itself, and rank is 0).

2. `find(self, x: int) -> int`:
Finds and returns the representative (root) of the set containing element `x`. Implements path compression so that every traversed node points directly to the root.

3. `union(self, x: int, y: int) -> bool`:
Merges the set containing `x` with the set containing `y` using union by rank (attaching the tree of smaller rank under the root of larger rank; if ranks are equal, increment the rank of the chosen new root).
Returns `True` if `x` and `y` were in different sets and successfully merged.
Returns `False` if `x` and `y` were already in the same set.

4. `connected(self, x: int, y: int) -> bool`:
Returns `True` if `x` and `y` belong to the same set, and `False` otherwise.
```

</details>

## Exemples

```console
>>> uf = UnionFind(5); uf.connected(0, 1)
False
```

```console
>>> uf = UnionFind(5); uf.union(0, 1)
True
```

```console
>>> uf = UnionFind(5); uf.union(0, 1); uf.connected(0, 1)
True
```

```console
>>> uf = UnionFind(5); uf.union(0, 1); uf.union(1, 2); uf.connected(0, 2)
True
```

```console
>>> uf = UnionFind(5); uf.union(0, 1); uf.union(0, 1)
False
```

```console
>>> uf = UnionFind(3); uf.union(0, 1); uf.union(1, 2); uf.find(0) == uf.find(2)
True
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
