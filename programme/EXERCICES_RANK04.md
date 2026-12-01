# Rank 04 — Python : les 7 exercices, classés par niveau

Sujets récupérés depuis [https://rank04.42exam.net/](https://rank04.42exam.net/).

Chaque fiche contient le sujet en français, l'original anglais, le prototype et les exemples. Le simulateur `./exam42` utilise ces sujets pour l'examen.

## Sommaire

- [Niveau 1](#niveau-1) — 2 exercices
- [Niveau 2](#niveau-2) — 2 exercices
- [Niveau 3](#niveau-3) — 2 exercices
- [Niveau 4](#niveau-4) — 1 exercice

---

## Niveau 1

**2 exercices.** bases.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 01 | [py_array_rotation_detector](exercises/rank04/level-1/py_array_rotation_detector.md) | `py_array_rotation_detector.py` | easy | `def array_rotation_detector(arr1: list, arr2: list) -> bool:` |
| 02 | [py_constellation_mapper](exercises/rank04/level-1/py_constellation_mapper.md) | `py_constellation_mapper.py` | medium | `def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:` |

---

## Niveau 2

**2 exercices.** chaînes et structures.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 03 | [py_list_intersection_finder](exercises/rank04/level-2/py_list_intersection_finder.md) | `py_list_intersection_finder.py` | easy | `def list_intersection_finder(lists: list[list[int]]) -> list[int]:` |
| 04 | [py_merge_sorted_lists](exercises/rank04/level-2/py_merge_sorted_lists.md) | `py_merge_sorted_lists.py` | medium | `def merge_sorted_lists(lists: list[list[int]]) -> list[int]:` |

---

## Niveau 3

**2 exercices.** algorithmes.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 05 | [py_palindrome_partitioner](exercises/rank04/level-3/py_palindrome_partitioner.md) | `py_palindrome_partitioner.py` | hard | `def palindrome_partitioner(s: str) -> int:` |
| 06 | [py_package_dependency_resolver](exercises/rank04/level-3/py_package_dependency_resolver.md) | `py_package_dependency_resolver.py` | hard | `def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:` |

---

## Niveau 4

**1 exercice.** avancé.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 07 | [py_sliding_window_maximum](exercises/rank04/level-4/py_sliding_window_maximum.md) | `py_sliding_window_maximum.py` | hard | `def sliding_window_maximum(nums: list[int], k: int) -> list[int]:` |

---

## Utiliser le simulateur

```bash
./exam42 start --rank 4
./exam42 list --rank 4
./exam42 show <nom> --rank 4
```

[← Tous les ranks](RANKS.md)

> Ressource non officielle, sans affiliation avec 42.
