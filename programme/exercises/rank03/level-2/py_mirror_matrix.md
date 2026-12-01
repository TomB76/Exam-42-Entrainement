# py_mirror_matrix

- **Rank** : 03
- **Niveau** : 2
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_mirror_matrix.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
```

## Sujet (français)

```text
Écris une fonction qui miroite une matrice 2D horizontalement en inversant chaque ligne.

La fonction doit :
- Prendre une liste 2D (matrice) d’entiers en entrée
- Retourner une nouvelle liste 2D où chaque ligne est inversée horizontalement
- Gérer des matrices de toute taille (carrées ou rectangulaires)
- Conserver l’ordre d’origine des lignes
- Ne pas modifier la matrice d’origine
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Given a 2D matrix (list of lists), return a new matrix where each row
is reversed.
```

</details>

## Exemples

```console
>>> mirror_matrix([[1,2,3],[4,5,6]])
[[3,2,1],[6,5,4]]
```

```console
>>> mirror_matrix([[1,2],[3,4],[5,6]])
[[2,1],[4,3],[6,5]]
```

```console
>>> mirror_matrix([[7]])
[[7]]
```

```console
>>> mirror_matrix([[1,2,3,4]])
[[4,3,2,1]]
```

```console
>>> mirror_matrix([[-1,-2],[-3,-4]])
[[-2,-1],[-4,-3]]
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
