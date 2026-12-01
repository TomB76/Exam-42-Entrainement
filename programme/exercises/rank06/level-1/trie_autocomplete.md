# trie_autocomplete

- **Rank** : 06
- **Niveau** : 1
- **Difficulté** : medium
- **Langage** : Python 3
- **Fichier attendu** : `trie_autocomplete.py`
- **Contraintes** : Pas de contrainte particulière

## Prototype

```python
def trie_autocomplete(words: list[str], prefix: str) -> list[str]:
```

## Sujet (français)

```text
Écris une fonction qui implémente un système d'autocomplétion à l'aide d'une structure de données Trie (arbre préfixe).
La fonction doit insérer une liste de mots dans le Trie et trouver tous les mots commençant par un préfixe donné.

La fonction doit :
- Construire un Trie à partir de la liste de mots.
- Renvoyer tous les mots uniques qui commencent par le préfixe donné.
- Renvoyer les résultats dans l'ordre alphabétique.
- Gérer un préfixe vide en renvoyant tous les mots uniques triés.
- Renvoyer une liste vide si aucune correspondance n'est trouvée.
- Être sensible à la casse.
- Veiller à ce que les doublons dans l'entrée n'apparaissent qu'une seule fois dans la sortie.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that implements an autocomplete system using a Trie (prefix tree) data structure.
The function should insert a list of words into the Trie and find all words that start with a given prefix.

The function should:
- Build a Trie from the list of words.
- Return all unique words that start with the given prefix.
- Return results in alphabetical (lexicographical) order.
- Handle an empty prefix by returning all unique words sorted.
- Return an empty list if no matches are found.
- Be case-sensitive.
- Ensure duplicate words in the input appear only once in the output.
```

</details>

## Exemples

```console
>>> trie_autocomplete(["apple", "app", "apricot", "banana"], "app")
["app", "apple"]
```

```console
>>> trie_autocomplete(["apple", "app", "apricot", "banana"], "ban")
["banana"]
```

```console
>>> trie_autocomplete(["hello", "world", "help", "heap"], "he")
["heap", "hello", "help"]
```

```console
>>> trie_autocomplete(["test"], "xyz")
[]
```

```console
>>> trie_autocomplete(["cat", "car", "card", "care"], "car")
["car", "card", "care"]
```

```console
>>> trie_autocomplete([], "test")
[]
```

```console
>>> trie_autocomplete(["a", "ab", "abc"], "")
["a", "ab", "abc"]
```

---

[← Retour à la liste](../../../EXERCICES_RANK06.md)
