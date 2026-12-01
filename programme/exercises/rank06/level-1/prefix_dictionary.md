# prefix_dictionary

- **Rank** : 06
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `prefix_dictionary.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
class PrefixDictionary:
    def __init__(self):
    def insert(self, word: str) -> None:
    def search(self, word: str) -> bool:
    def starts_with(self, prefix: str) -> bool:
```

## Sujet (français)

```text
Implémente une classe nommée `PrefixDictionary` représentant un arbre préfixe (Trie).

La classe doit fournir les méthodes suivantes :

1. `__init__(self)` :
Initialise un dictionnaire de préfixes vide.

2. `insert(self, word: str) -> None` :
Insère la chaîne `word` dans le dictionnaire de préfixes.

3. `search(self, word: str) -> bool` :
Renvoie `True` si la chaîne exacte `word` a été insérée dans le dictionnaire, et `False` sinon.

4. `starts_with(self, prefix: str) -> bool` :
Renvoie `True` s'il existe une chaîne précédemment insérée qui commence par le `prefix` donné, et `False` sinon.

Toutes les entrées sont composées uniquement de lettres minuscules (`'a'` - `'z'`).
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Implement a class named `PrefixDictionary` that represents a prefix tree (Trie).

The class must provide the following methods:

1. `__init__(self)`:
Initializes an empty prefix dictionary.

2. `insert(self, word: str) -> None`:
Inserts the string `word` into the prefix dictionary.

3. `search(self, word: str) -> bool`:
Returns `True` if the exact string `word` has been inserted into the prefix dictionary, and `False` otherwise.

4. `starts_with(self, prefix: str) -> bool`:
Returns `True` if there is any previously inserted string that begins with the given `prefix`, and `False` otherwise.

All inputs consist only of lowercase English letters (`'a'` - `'z'`).
```

</details>

## Exemples

```console
>>> d = PrefixDictionary(); d.insert("apple"); d.search("apple")
True
```

```console
>>> d = PrefixDictionary(); d.insert("apple"); d.search("app")
False
```

```console
>>> d = PrefixDictionary(); d.insert("apple"); d.starts_with("app")
True
```

```console
>>> d = PrefixDictionary(); d.insert("apple"); d.insert("app"); d.search("app")
True
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
