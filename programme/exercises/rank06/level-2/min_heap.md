# min_heap

- **Rank** : 06
- **Niveau** : 2
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `min_heap.py`
- **Contraintes** : Fonctions interdites : heapq

## Prototype

```python
class MinHeap:
    def __init__(self):
    def push(self, val: int) -> None:
    def pop(self) -> int | None:
    def peek(self) -> int | None:
    def size(self) -> int:
```

## Sujet (français)

```text
Implémente une classe nommée `MinHeap` représentant un tas binaire minimum (Min-Heap) stocké dans une liste Python.

La classe doit fournir les méthodes suivantes :

1. `__init__(self)` :
Initialise un tas binaire minimum vide.

2. `push(self, val: int) -> None` :
Insère `val` dans le tas avec une complexité temporelle en $O(\log n)$ (sift up).

3. `pop(self) -> int | None` :
Extrait et renvoie la valeur minimale du tas avec une complexité temporelle en $O(\log n)$ (sift down). Renvoie `None` si le tas est vide.

4. `peek(self) -> int | None` :
Renvoie la valeur minimale sans la retirer avec une complexité temporelle en $O(1)$. Renvoie `None` si le tas est vide.

5. `size(self) -> int` :
Renvoie le nombre total d'éléments présents dans le tas en temps $O(1)$.

L'utilisation du module `heapq` est interdite.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Implement a class named `MinHeap` that implements a binary minimum heap stored within a Python list.

The class must provide the following methods:

1. `__init__(self)`:
Initializes an empty binary min-heap.

2. `push(self, val: int) -> None`:
Inserts `val` into the heap in $O(\log n)$ time complexity (sift up).

3. `pop(self) -> int | None`:
Removes and returns the minimum value from the heap in $O(\log n)$ time complexity (sift down). Returns `None` if the heap is empty.

4. `peek(self) -> int | None`:
Returns the minimum value without removing it in $O(1)$ time complexity. Returns `None` if the heap is empty.

5. `size(self) -> int`:
Returns the total number of elements currently stored in the heap in $O(1)$ time complexity.

You may not use the built-in `heapq` module.
```

</details>

## Exemples

```console
>>> h = MinHeap(); h.push(5); h.push(3); h.push(8); h.peek()
3
```

```console
>>> h = MinHeap(); h.push(5); h.push(3); h.push(8); h.pop()
3
```

```console
>>> h = MinHeap(); h.push(5); h.push(3); h.push(8); h.pop(); h.peek()
5
```

```console
>>> h = MinHeap(); h.push(5); h.push(3); h.push(8); h.size()
3
```

```console
>>> h = MinHeap(); h.pop()
None
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
