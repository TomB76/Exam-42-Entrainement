# Rank 06 — Python : les 9 exercices, classés par niveau

Sujets récupérés depuis [https://rank06.42exam.net/](https://rank06.42exam.net/).

Chaque fiche contient le sujet en français, l'original anglais, le prototype et les exemples. Le simulateur `./exam42` utilise ces sujets pour l'examen.

## Sommaire

- [Niveau 1](#niveau-1) — 5 exercices
- [Niveau 2](#niveau-2) — 4 exercices

---

## Niveau 1

**5 exercices.** bases.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 01 | [prefix_dictionary](exercises/rank06/level-1/prefix_dictionary.md) | `prefix_dictionary.py` | medium | `class PrefixDictionary:` |
| 02 | [pack_strings](exercises/rank06/level-1/pack_strings.md) | `pack_strings.py` | medium | `def pack(strs: list[str]) -> str:` |
| 03 | [task_order](exercises/rank06/level-1/task_order.md) | `task_order.py` | medium | `def task_order(n: int, prereqs: list[list[int]]) -> list[int]:` |
| 04 | [redundant_link](exercises/rank06/level-1/redundant_link.md) | `redundant_link.py` | medium | `def redundant_link(edges: list[list[int]]) -> list[int]:` |
| 08 | [trie_autocomplete](exercises/rank06/level-1/trie_autocomplete.md) | `trie_autocomplete.py` | medium | `def trie_autocomplete(words: list[str], prefix: str) -> list[str]:` |

---

## Niveau 2

**4 exercices.** chaînes et structures.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 05 | [union_find_system](exercises/rank06/level-2/union_find_system.md) | `union_find_system.py` | hard | `class UnionFind:` |
| 06 | [cache_keeper](exercises/rank06/level-2/cache_keeper.md) | `cache_keeper.py` | hard | `class CacheKeeper:` |
| 07 | [min_heap](exercises/rank06/level-2/min_heap.md) | `min_heap.py` | hard | `class MinHeap:` |
| 09 | [bridge_finder](exercises/rank06/level-2/bridge_finder.md) | `bridge_finder.py` | hard | `def bridge_finder(graph: dict[int, list[int]]) -> list[tuple[int, int]]:` |

---

## Utiliser le simulateur

```bash
./exam42 start --rank 6
./exam42 list --rank 6
./exam42 show <nom> --rank 6
```

[← Tous les ranks](RANKS.md)

> Ressource non officielle, sans affiliation avec 42.
