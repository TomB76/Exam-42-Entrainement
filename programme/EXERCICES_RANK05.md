# Rank 05 — Python : les 8 exercices, classés par niveau

Sujets récupérés depuis [https://rank05.42exam.net/](https://rank05.42exam.net/).

Chaque fiche contient le sujet en français, l'original anglais, le prototype et les exemples. Le simulateur `./exam42` utilise ces sujets pour l'examen.

## Sommaire

- [Niveau 1](#niveau-1) — 4 exercices
- [Niveau 2](#niveau-2) — 2 exercices
- [Niveau 3](#niveau-3) — 2 exercices

---

## Niveau 1

**4 exercices.** bases.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 01 | [py_compress_decompress](exercises/rank05/level-1/py_compress_decompress.md) | `py_compress_decompress.py` | easy | `def compress(s: str) -> str:` |
| 02 | [py_nebular_compressor](exercises/rank05/level-1/py_nebular_compressor.md) | `py_nebular_compressor.py` | easy | `def py_nebular_compressor(action: str, data: str) -> str:` |
| 03 | [py_spiral_matrix](exercises/rank05/level-1/py_spiral_matrix.md) | `py_spiral_matrix.py` | medium | `def generate_spiral(n: int) -> list[list[int]]:` |
| 05 | [py_room_scheduler](exercises/rank05/level-1/py_room_scheduler.md) | `py_room_scheduler.py` | medium | `def py_room_scheduler(meetings: list[list[int]]) -> dict[str, Any]:` |

---

## Niveau 2

**2 exercices.** chaînes et structures.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 04 | [py_graph_cycle_detector](exercises/rank05/level-2/py_graph_cycle_detector.md) | `py_graph_cycle_detector.py` | medium | `def py_graph_cycle_detector(graph: dict[int, list[int]]) -> bool:` |
| 06 | [py_island_matrix_counter](exercises/rank05/level-2/py_island_matrix_counter.md) | `py_island_matrix_counter.py` | medium | `def island_matrix_counter(matrix: list[list[str]]) -> int:` |

---

## Niveau 3

**2 exercices.** algorithmes.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 07 | [py_prism_detector](exercises/rank05/level-3/py_prism_detector.md) | `py_prism_detector.py` | hard | `def prism_detector(grid: list[str], pattern: str):` |
| 08 | [py_word_ladder](exercises/rank05/level-3/py_word_ladder.md) | `py_word_ladder.py` | hard | `def word_ladder(start: str, end: str, sentence: list[str]) -> int:` |

---

## Utiliser le simulateur

```bash
./exam42 start --rank 5
./exam42 list --rank 5
./exam42 show <nom> --rank 5
```

[← Tous les ranks](RANKS.md)

> Ressource non officielle, sans affiliation avec 42.
