# cache_keeper

- **Rank** : 06
- **Niveau** : 2
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `cache_keeper.py`
- **Contraintes** : Fonctions interdites : collections.OrderedDict

## Prototype

```python
class CacheKeeper:
    def __init__(self, capacity: int):
    def get(self, key: int) -> int:
    def put(self, key: int, value: int) -> None:
```

## Sujet (français)

```text
Implémente une classe nommée `CacheKeeper` représentant une mémoire cache LRU (Least Recently Used) de capacité fixe.

La classe doit fournir les méthodes suivantes :

1. `__init__(self, capacity: int)` :
Initialise le cache LRU avec une capacité positive `capacity`.

2. `get(self, key: int) -> int` :
Renvoie la valeur associée à `key` si la clé existe dans le cache, ou `-1` sinon. Une lecture réussie marque la clé comme étant la plus récemment utilisée.

3. `put(self, key: int, value: int) -> None` :
Insère ou met à jour la paire clé-valeur. La clé devient la plus récemment utilisée. Si le nombre de clés dépasse `capacity`, la clé la moins récemment utilisée est évincée.

Les opérations doivent viser une complexité temporelle moyenne en $O(1)$.
L'utilisation de `collections.OrderedDict` est interdite.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Implement a class named `CacheKeeper` that implements a Least Recently Used (LRU) cache with a fixed capacity.

The class must provide the following methods:

1. `__init__(self, capacity: int)`:
Initializes the LRU cache with a positive `capacity`.

2. `get(self, key: int) -> int`:
Returns the value of the `key` if the key exists in the cache, or `-1` if it does not. A successful `get` marks the accessed key as most recently used.

3. `put(self, key: int, value: int) -> None`:
Inserts or updates the `key` with `value`. The inserted or updated key becomes most recently used. If the number of keys exceeds `capacity`, evicts the least recently used key.

Operations should aim for average $O(1)$ time complexity.
You may not use `collections.OrderedDict`.
```

</details>

## Exemples

```console
>>> c = CacheKeeper(2); c.put(1, 1); c.put(2, 2); c.get(1)
1
```

```console
>>> c = CacheKeeper(2); c.put(1, 1); c.put(2, 2); c.put(3, 3); c.get(1)
-1
```

```console
>>> c = CacheKeeper(2); c.put(1, 1); c.put(2, 2); c.get(1); c.put(3, 3); c.get(2)
-1
```

```console
>>> c = CacheKeeper(2); c.put(1, 1); c.put(2, 2); c.get(1); c.put(3, 3); c.get(1)
1
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
