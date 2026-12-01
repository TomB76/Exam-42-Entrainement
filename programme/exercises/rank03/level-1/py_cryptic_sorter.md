# py_cryptic_sorter

- **Rank** : 03
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : Python 3
- **Fichier attendu** : `py_cryptic_sorter.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def cryptic_sorter(strings: list[str]) -> list[str]:

The function should return the sorted list.

Your function must handle:
  - Empty strings and empty lists
  - Mixed case strings (treat as lowercase for sorting)
  - Special characters (ignore for vowel counting)
```

## Sujet (français)

```text
Écris une fonction qui trie une liste de chaînes avec une priorité à trois niveaux :
1. Tri principal : par longueur (croissant)
2. Tri secondaire : lexicographique (alphabétique, insensible à la casse, croissant)
3. Tri tertiaire : par nombre de voyelles (croissant, si longueur et ordre lexicographique égaux)

La fonction doit gérer :
- Chaînes vides et listes vides
- Casses mixtes (traiter comme des minuscules pour le tri)
- Caractères spéciaux (les ignorer pour compter les voyelles)

**Fonctions interdites : sorted(), list.sort()**
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that sorts a list of strings according to multiple criteria:
1. Primary sort: By string length (shortest first)
2. Secondary sort: ASCII order, except letters are compared case-insensitively
   (for strings of same length)
3. Tertiary sort: By number of vowels (ascending, for same length and lexically equal)
4. Equal strings will appear in the same order as in the input list.

**Forbidden functions: sorted(), list.sort()**
```

</details>

## Exemples

```console
>>> cryptic_sorter(["apple","cat","banana","dog","elephant"])
["cat","dog","apple","banana","elephant"]
```

```console
>>> cryptic_sorter(["aaa","bbb","AAA","BBB"])
["aaa", "AAA", "bbb", "BBB"]
```

```console
>>> cryptic_sorter(["hello","world","hi","test"])
["hi","test","hello","world"]
```

```console
>>> cryptic_sorter([])
[]
```

```console
>>> cryptic_sorter([""])
[""]
```

---

[← Retour à la liste](../../../EXERCICES_RANK03.md)
