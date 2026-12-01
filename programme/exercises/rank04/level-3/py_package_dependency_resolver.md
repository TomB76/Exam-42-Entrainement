# py_package_dependency_resolver

- **Rank** : 04
- **Niveau** : 3
- **Difficulté** : hard
- **Langage** : Python 3
- **Fichier attendu** : `py_package_dependency_resolver.py`
- **Contraintes** : Fonctions interdites : graphlib.TopologicalSorter

## Prototype

```python
def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
```

## Sujet (français)

```text
Écris une fonction qui détermine un ordre d'installation valide des paquets en résolvant les dépendances. Utilise le tri topologique pour t'assurer que les dépendances sont installées avant les paquets qui les requièrent.

La fonction doit :
- Prendre un dictionnaire dont les clés sont les noms de paquets et les valeurs des listes de dépendances
- Renvoyer les paquets dans l'ordre d'installation (les dépendances en premier)
- Renvoyer une liste vide si aucun ordre valide n'existe (dépendances circulaires)
- Gérer les entrées vides et les chaînes de dépendances isolées
- Ignorer les références à des paquets absents du dictionnaire d'entrée
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Write a function that determines a valid package installation order by resolving dependencies. Use topological sorting to ensure dependencies are installed before the packages that require them.

The function should:
- Take a dictionary where keys are package names and values are lists of dependencies
- Return packages in installation order (dependencies first)
- Return empty list if no valid order exists (circular dependencies)
- Handle empty input and isolated dependency chains
- Ignore references to packages not in the input dictionary

Algorithm requirements:
- Use topological sorting (e.g., Kahn's algorithm)
- Process packages with no remaining dependencies first
- Ensure deterministic output when multiple valid orders exist

Edge cases to handle:
- Empty input: return empty list
- Packages with no dependencies: include in output first
- Multiple independent chains: process all chains
- Circular dependencies: return empty list
- Non-existent dependencies: ignore missing packages
- Self-dependencies: return empty list

Notes:
- For deterministic output, process packages alphabetically when choices exist
- A package cannot be installed until all its dependencies are installed
- If any circular dependency exists, no valid installation order is possible
```

</details>

## Exemples

```console
>>> package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []})
["driver", "database", "app"]
```

```console
>>> package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]})
["A", "B", "C"]
```

```console
>>> package_dependency_resolver({})
[]
```

```console
>>> package_dependency_resolver({"X": ["Y"], "Y": ["X"]})
[]
```

```console
>>> package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]})
["api", "web", "backend", "frontend"]
```

---

[← Retour à la liste](../../../EXERCICES_RANK04.md)
