# py_room_scheduler

- **Rank** : 05
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `py_room_scheduler.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def py_room_scheduler(meetings: list[list[int]]) -> dict[str, Any]:
```

## Sujet (français)

```text
Écris une fonction qui détermine le nombre minimal de salles de réunion nécessaires et attribue les créneaux sans chevauchement.

Chaque réunion est une liste `[start_time, end_time]`.

La fonction doit :
- Renvoyer un dictionnaire avec `"total_rooms"` (nombre de salles) et `"schedule"` (créneaux attribués par salle).
- Renvoyer `{"total_rooms": 0, "schedule": []}` si la liste est vide.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that determines the minimum number of meeting rooms required to schedule a list of meeting time intervals without overlap, and assigns meetings to rooms.

Each meeting is represented as a list of two integers `[start_time, end_time]`.

The function should:
- Sort meetings by start time and assign them to available rooms sequentially.
- Return a dictionary containing:
  - `"total_rooms"`: the integer count of rooms required.
  - `"schedule"`: a list of lists containing the scheduled intervals for each room.
- If the input list is empty, return `{"total_rooms": 0, "schedule": []}`.
```

</details>

## Exemples

```console
>>> py_room_scheduler([[0, 30], [5, 10], [15, 20]])
{"total_rooms": 2, "schedule": [[[0, 30]], [[5, 10], [15, 20]]]}
```

```console
>>> py_room_scheduler([])
{"total_rooms": 0, "schedule": []}
```

---

[← Retour à la liste](../../../EXERCICES_RANK05.md)
