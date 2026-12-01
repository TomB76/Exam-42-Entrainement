# py_twist_sequence

- **Rank** : 03
- **Niveau** : 5
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_twist_sequence.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def twist_sequence(arr: list[int], k: int) -> list[int]:
```

## Sujet (français)

```text
Écris une fonction qui effectue une rotation à droite d'un tableau de k positions. Une rotation à droite de k signifie que les k derniers éléments sont déplacés vers l'avant.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that rotates an array to the right by k positions.
Rotating right by k means the last k elements move to the front.
```

</details>

## Exemples

```console
>>> twist_sequence([1,2,3,4,5], 2)
[4,5,1,2,3]
```

```console
>>> twist_sequence([1,2,3], 1)
[3,1,2]
```

```console
>>> twist_sequence([1,2,3,4], 0)
[1,2,3,4]
```

```console
>>> twist_sequence([1,2,3], 5)
[2,3,1]
```

```console
>>> twist_sequence([], 3)
[]
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
