# Rank 03 — Python : les 14 exercices, classés par niveau

Sujets récupérés depuis [https://rank03.42exam.net/](https://rank03.42exam.net/).

Chaque fiche contient le sujet en français, l'original anglais, le prototype et les exemples. Le simulateur `./exam42` utilise ces sujets pour l'examen.

## Sommaire

- [Niveau 1](#niveau-1) — 2 exercices
- [Niveau 2](#niveau-2) — 2 exercices
- [Niveau 3](#niveau-3) — 4 exercices
- [Niveau 4](#niveau-4) — 3 exercices
- [Niveau 5](#niveau-5) — 2 exercices
- [Niveau 6](#niveau-6) — 1 exercice

---

## Niveau 1

**2 exercices.** bases.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 01 | [py_bracket_validator](exercises/rank03/level-1/py_bracket_validator.md) | `py_bracket_validator.py` | easy | `def bracket_validator(s: str) -> bool:` |
| 02 | [py_cryptic_sorter](exercises/rank03/level-1/py_cryptic_sorter.md) | `py_cryptic_sorter.py` | easy | `def cryptic_sorter(strings: list[str]) -> list[str]:` |

---

## Niveau 2

**2 exercices.** chaînes et structures.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 03 | [py_echo_validator](exercises/rank03/level-2/py_echo_validator.md) | `py_echo_validator.py` | easy | `def echo_validator(text: str) -> bool:` |
| 04 | [py_mirror_matrix](exercises/rank03/level-2/py_mirror_matrix.md) | `py_mirror_matrix.py` | easy | `def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:` |

---

## Niveau 3

**4 exercices.** algorithmes.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 05 | [py_hidenp](exercises/rank03/level-3/py_hidenp.md) | `py_hidenp.py` | medium | `def hidenp(small: str, big: str) -> bool:` |
| 06 | [py_inter](exercises/rank03/level-3/py_inter.md) | `py_inter.py` | medium | `def inter(s1: str, s2: str) -> str:` |
| 07 | [py_number_base_converter](exercises/rank03/level-3/py_number_base_converter.md) | `py_number_base_converter.py` | medium | `def number_base_converter(number: str, from_base: int, to_base: int) -> str:` |
| 08 | [py_pattern_tracker](exercises/rank03/level-3/py_pattern_tracker.md) | `py_pattern_tracker.py` | medium | `def pattern_tracker(text: str) -> int:` |

---

## Niveau 4

**3 exercices.** avancé.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 09 | [py_anagram](exercises/rank03/level-4/py_anagram.md) | `py_anagram.py` | medium | `def anagram(s1: str, s2: str) -> bool:` |
| 10 | [py_shadow_merge](exercises/rank03/level-4/py_shadow_merge.md) | `py_shadow_merge.py` | medium | `def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:` |
| 11 | [py_string_permutation_checker](exercises/rank03/level-4/py_string_permutation_checker.md) | `py_string_permutation_checker.py` | medium | `def string_permutation_checker(s1: str, s2: str) -> bool:` |

---

## Niveau 5

**2 exercices.** expert.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 12 | [py_string_sculptor](exercises/rank03/level-5/py_string_sculptor.md) | `py_string_sculptor.py` | hard | `def string_sculptor(text: str) -> str:` |
| 13 | [py_twist_sequence](exercises/rank03/level-5/py_twist_sequence.md) | `py_twist_sequence.py` | hard | `def twist_sequence(arr: list[int], k: int) -> list[int]:` |

---

## Niveau 6

**1 exercice.** expert.

| # | Exercice | Fichier | Difficulté | Prototype |
|---|----------|---------|------------|-----------|
| 14 | [py_whisper_cipher](exercises/rank03/level-6/py_whisper_cipher.md) | `py_whisper_cipher.py` | hard | `def whisper_cipher(text: str, shift: int) -> str:` |

---

## Utiliser le simulateur

```bash
./exam42 start --rank 3
./exam42 list --rank 3
./exam42 show <nom> --rank 3
```

[← Tous les ranks](RANKS.md)

> Ressource non officielle, sans affiliation avec 42.
