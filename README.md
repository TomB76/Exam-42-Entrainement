# Grademe — simulateur des exams du nouveau tronc commun

Un simulateur local des **Exam Rank 02 à 06** de 42, construit à partir des
sujets publiés sur [42exam.net](https://42exam.net/) :

| Rank | Langage | Exercices | Niveaux à valider |
|------|---------|-----------|-------------------|
| [Rank 02](programme/EXERCICES.md) | C | 58 | 4 |
| [Rank 03](programme/EXERCICES_RANK03.md) | Python 3 | 14 | 6 |
| [Rank 04](programme/EXERCICES_RANK04.md) | Python 3 | 7 | 4 |
| [Rank 05](programme/EXERCICES_RANK05.md) | Python 3 | 8 | 3 |
| [Rank 06](programme/EXERCICES_RANK06.md) | Python 3 | 9 | 2 |
| **Total** | | **96** | |

Le déroulé reprend celui de l'exam shell :

- un exercice tiré au hasard par niveau ;
- un nombre de niveaux variable selon le rank ;
- **4 heures** par défaut (configurable) ;
- un rendu à écrire dans `session/rendu/<exercice>/` ;
- une commande `grademe` qui teste le rendu ;
- passage au niveau suivant **uniquement** si tous les tests passent ;
- examen réussi après avoir validé tous les niveaux du rank.

> Projet non officiel, sans affiliation avec 42. Les sujets appartiennent à
> leurs auteurs ; ils sont ici regroupés pour l'entraînement.

---

## Prérequis

- Python 3.9+ (simulateur et ranks Python)
- `gcc` ou `cc` pour le Rank 02 (C)
- Linux / macOS
- Facultatif : `norminette` pour le Rank 02 (informative, non bloquante)

Aucune dépendance Python externe.

---

## Démarrage rapide

Toutes les commandes se lancent depuis la racine du projet.

```bash
./exam42 ranks          # voir les ranks disponibles
./exam42 start          # menu interactif de choix du rank
```

Ou directement :

```bash
./exam42 start --rank 2    # Rank 02 (C)
./exam42 start --rank 3    # Rank 03 (Python)
./exam42 start --rank 4    # Rank 04 (Python)
./exam42 start --rank 5    # Rank 05 (Python)
./exam42 start --rank 6    # Rank 06 (Python)
```

Pendant une session :

```bash
./exam42 subject       # sujet courant (français par défaut)
./exam42 grademe       # tester le rendu
./exam42 status        # rank, niveau, chrono
./exam42 list          # exercices du rank courant
./exam42 show <nom>    # sujet complet
./exam42 new           # (entraînement) autre exercice
```

`start` ouvre un shell interactif :

```
exam42 R3 L1/6 py_bracket_validator > subject
exam42 R3 L1/6 py_bracket_validator > grademe
exam42 R3 L1/6 py_bracket_validator > status
exam42 R3 L1/6 py_bracket_validator > quit
```

Quitter le shell **ne met pas fin** à l'examen : le chrono continue. Pour
reprendre :

```bash
./exam42
```

### Entraînement libre

```bash
# Sans chrono, sur un rank et un niveau donnés
./exam42 start --rank 3 --practice --level 2

# Sur un exercice précis
./exam42 start --rank 3 --practice --exercise py_anagram

# Autre exercice du même niveau
./exam42 new
```

---

## Choisir un rank

```bash
./exam42 ranks                  # tableau des ranks
./exam42 start                  # menu interactif
./exam42 start --rank 5         # choix direct
./exam42 list --rank 4          # sujets du Rank 04
./exam42 list 2 --rank 3        # niveau 2 du Rank 03
./exam42 show py_anagram --rank 3
```

Sans `--rank`, `list` utilise le rank de la session courante (ou le Rank 02).
`show` cherche dans tous les ranks et demande `--rank` en cas d'ambiguïté.

---

## Commandes

| Commande | Effet |
|----------|-------|
| `./exam42 ranks` | liste les ranks et leurs counts |
| `./exam42 start [--rank N]` | nouvelle session d'examen (4 h) |
| `./exam42 start --rank N --time 180` | examen de 3 h |
| `./exam42 start --seed 42` | exercices reproductibles |
| `./exam42 start --force` | archive la session existante et recommence |
| `./exam42 start --rank N --practice [...]` | entraînement sans chrono |
| `./exam42 grademe` | teste l'exercice courant |
| `./exam42 status` | état, rank, niveau, chrono |
| `./exam42 subject [--en]` | sujet courant |
| `./exam42 list [niveau] [--rank N]` | exercices d'un rank |
| `./exam42 show <nom> [--rank N]` | sujet complet |
| `./exam42 new [niveau]` | (entraînement) autre exercice |
| `./exam42 abort --force` | abandonner la session |
| `./exam42 reset --force` | archiver la session courante |

Dans le shell : `subject`, `grademe`, `status`, `list`, `show`, `new`,
`abort`, `help`, `quit`.

---

## Langue des sujets

Les sujets sont affichés **en français par défaut**. L'original anglais reste
disponible :

```bash
./exam42 subject --en
./exam42 show py_anagram --rank 3 --en
./exam42 --lang en start --rank 4
./exam42 --fr start --rank 2
```

Chaque dossier d'exercice contient `subject.txt` (langue choisie),
`subject.fr.txt` et `subject.en.txt`. Les fiches `programme/exercises/` sont
bilingues.

---

## Règles de validation

### Rank 02 (C)

1. Compilation avec `gcc -Wall -Wextra -Werror -std=c99`.
2. Tests cachés : comparaison exacte de la sortie standard et du code de
   retour (programmes), ou harnais C (fonctions).
3. Norminette informative si installée.
4. Si tout passe : niveau validé, dossier conservé, exercice suivant tiré.

### Ranks 03 à 06 (Python)

1. Le fichier `.py` est importé par un harnais Python.
2. Les **exemples du sujet** sont exécutés (appels de fonctions, méthodes,
   classes) et comparés aux résultats attendus.
3. Si un exemple échoue, le test est refusé et le détail est affiché.
4. Si tout passe : niveau validé, dossier conservé, exercice suivant tiré.

> Les ranks Python sont donc testés sur les exemples officiels du sujet, pas
> sur des tests cachés supplémentaires. Le Rank 02 utilise, lui, des tests
> cachés.

La comparaison C est faite **octet par octet** ; les caractères invisibles
sont rendus explicitement (`\0`, `\t`, `\r`, `\xNN`) avec un diagnostic
hexadécimal. Un exercice déjà validé ne peut pas être rejoué dans la même
session.

### Compilation C plus souple

```bash
EXAM42_NO_WERROR=1 ./exam42 grademe
CC=clang ./exam42 grademe
```

---

## Tous les sujets

- **[RANKS.md](programme/RANKS.md)** — vue d'ensemble des 5 ranks.
- **[Rank 02](programme/EXERCICES.md)** — 58 exercices C.
- **[Rank 03](programme/EXERCICES_RANK03.md)** — 14 exercices Python.
- **[Rank 04](programme/EXERCICES_RANK04.md)** — 7 exercices Python.
- **[Rank 05](programme/EXERCICES_RANK05.md)** — 8 exercices Python.
- **[Rank 06](programme/EXERCICES_RANK06.md)** — 9 exercices Python.

Chaque fiche contient la traduction française, l'original anglais, le
prototype, les contraintes et les exemples.

En terminal :

```bash
./exam42 list --rank 3
./exam42 list 2 --rank 4
./exam42 show py_bracket_validator --rank 3
```

---

## Structure du projet

```
Grademe/
├── exam42                       # lanceur
├── README.md                    # ce fichier
├── programme/                   # tout le programme exam42
│   ├── exam42.py                # simulateur multi-rank
│   ├── data/
│   │   ├── ranks.json           # metadata des ranks
│   │   ├── rank02.json ... rank06.json
│   │   └── translations_fr.json # traductions manuelles du Rank 02
│   ├── RANKS.md                 # index des ranks
│   ├── EXERCICES*.md            # index par rank
│   ├── exercises/               # fiches Markdown
│   │   ├── level-1/ ...         # Rank 02
│   │   └── rank03/ ... rank06/  # autres ranks
│   ├── tests/
│   │   ├── specs.json           # tests C du Rank 02
│   │   ├── refs/                # solutions C de référence
│   │   ├── harness/             # harnais C
│   │   ├── headers/             # headers C fournis
│   │   ├── python/runner.py     # harnais des exemples Python
│   │   └── python_refs/         # solutions Python de référence
│   ├── tools/
│   │   ├── build_docs.py
│   │   ├── scrape_ranks.py      # met à jour les 5 ranks
│   │   ├── scrape_rank02.py     # ancien scraper Rank 02
│   │   └── selftest.py
│   └── src/data.js              # données brutes du Rank 02
├── session/                     # session courante
│   ├── state.json
│   ├── subject.txt
│   ├── rendu/<exercice>/        # un dossier par exercice
│   └── .exam/                   # compilation interne
└── archive/                     # anciennes sessions archivées
```

Chaque exercice travaille dans son propre dossier
`session/rendu/<nom_exercice>/`. Quand tu passes au niveau suivant, **le
dossier précédent reste en place**. Un fichier `.validated` est ajouté dans
les dossiers validés.

Les sessions précédentes sont déplacées dans `archive/` (par `start --force`
ou `reset`).

### Fichiers fournis

Pour le Rank 02, certains sujets demandent un header. Le simulateur le place
dans `session/rendu/<exercice>/` :

- `ft_list.h` pour `ft_list_size`, `ft_list_foreach`, `ft_list_remove_if` ;
- `list.h` pour `sort_list` ;
- `flood_fill.h` pour `flood_fill`.

Pour `do_op`, le fichier attendu est `do_op.c` ; mets tout le programme dans
ce fichier (pas de fichiers `.c` supplémentaires).

---

## Auto-test

```bash
python3 programme/tools/selftest.py
```

Le script utilise un dossier temporaire et ne touche pas à `session/`. Il
vérifie les 96 exercices et un examen complet pour chacun des 5 ranks.

Pour régénérer la documentation :

```bash
python3 programme/tools/build_docs.py
```

## Mise à jour des sujets

```bash
python3 programme/tools/scrape_ranks.py   # télécharge les ranks 02 à 06
python3 programme/tools/build_docs.py     # régénère les fiches
python3 programme/tools/selftest.py       # vérifie les 96 exercices
```

Node.js est requis uniquement pour le scraper (conversion du JavaScript du
site).

---

## Limites assumées

- Les tests Python sont basés sur les exemples des sujets, pas sur des tests
  cachés supplémentaires.
- Un exercice C est validé sur la sortie standard et le code de retour ; les
  fuites mémoire ne sont pas détectées.
- La norminette est informative, pas éliminatoire.
- Le chrono est vérifié au début de chaque commande ; il ne s'affiche pas en
  temps réel pendant que tu écris ton code.
- Les solutions de référence sont présentes dans `programme/tests/` : ne les
  ouvre pas si tu veux t'entraîner dans les conditions réelles.
- Les traductions françaises sont non officielles ; en cas de doute, le texte
  anglais de 42 fait foi (`--en`).
