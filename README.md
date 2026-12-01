# exam42 — simulateur d'examen Rank 02 (C)

Un simulateur local de l'**Exam Rank 02** de 42, construit à partir des
58 sujets C publiés sur [rank02.42exam.net](https://rank02.42exam.net/).

Le déroulé reprend celui de l'exam shell :

- **4 niveaux**, un exercice tiré au hasard par niveau ;
- **4 heures** par défaut (configurable) ;
- un rendu à écrire dans `session/rendu/<exercice>/` ;
- une commande `grademe` qui compile, exécute des tests cachés et compare
  la sortie attendue ;
- passage au niveau suivant **uniquement** si tous les tests passent ;
- examen réussi après **4/4 niveaux validés**.

> Projet non officiel, sans affiliation avec 42. Les sujets appartiennent à
> leurs auteurs ; ils sont ici regroupés pour l'entraînement.

---

## Prérequis

- Python 3.9+
- `gcc` (ou `cc`), avec `-std=c99`
- Linux / macOS
- Facultatif : `norminette` (les erreurs de norme sont affichées mais ne
  bloquent pas la validation)

Aucune dépendance Python externe.

---

## Démarrage rapide

Toutes les commandes se lancent depuis la racine du projet (là où se trouve
le lanceur `exam42`).

```bash
# Examen complet, chronométré (4 h)
./exam42 start

# Afficher le sujet courant
./exam42 subject

# Écrire la solution
nano session/rendu/first_word/first_word.c

# Compiler + tester
./exam42 grademe

# Voir le niveau, le chrono, les exercices validés
./exam42 status
```

`start` ouvre un shell interactif :

```
exam42 L1/4 first_word > subject
exam42 L1/4 first_word > grademe
exam42 L1/4 first_word > status
exam42 L1/4 first_word > quit
```

Quitter le shell **ne met pas fin** à l'examen : le chrono continue. Pour
reprendre :

```bash
./exam42
```

### Langue des sujets

Les sujets sont affichés **en français par défaut** (traduction non
officielle). L'original anglais reste disponible :

```bash
./exam42 subject --en       # sujet courant en anglais
./exam42 show ft_split --en # un sujet précis en anglais
./exam42 --lang en start    # démarrer directement en anglais
./exam42 --fr start         # revenir au français (défaut)
```

Chaque dossier d'exercice contient les deux versions :
`subject.txt` (langue choisie au démarrage), `subject.fr.txt` et
`subject.en.txt`. Les fiches `exercises/` sont bilingues.

### Entraînement libre

```bash
# Sans chrono, sur un niveau donné
./exam42 start --practice --level 2

# Sur un exercice précis
./exam42 start --practice --exercise ft_split

# Autre exercice du même niveau
./exam42 new
```

---

## Commandes

| Commande | Effet |
|----------|-------|
| `./exam42 start` | nouvelle session d'examen (4 h) |
| `./exam42 start --time 180` | examen de 3 h |
| `./exam42 start --seed 42` | exercices reproductibles |
| `./exam42 start --force` | archive la session existante et recommence |
| `./exam42 start --practice [--level N] [--exercise nom]` | entraînement sans chrono |
| `./exam42 grademe` | compile et teste `session/rendu/<exercice>/` |
| `./exam42 status` | état, niveau, chrono, validations |
| `./exam42 subject` | sujet courant (français par défaut) |
| `./exam42 subject --en` | sujet courant en anglais |
| `./exam42 list [niveau]` | les 58 exercices, classés par niveau |
| `./exam42 show <nom>` | sujet complet d'un exercice |
| `./exam42 new [niveau]` | (entraînement) tirer un autre exercice |
| `./exam42 abort --force` | abandonner la session |
| `./exam42 reset --force` | archiver la session courante |

Dans le shell : `subject`, `grademe`, `status`, `list`, `show`, `new`,
`abort`, `help`, `quit`.

---

## Règles de validation

À chaque `grademe` :

1. **Compilation** des fichiers attendus avec
   `gcc -Wall -Wextra -Werror -std=c99`.
   En cas d'échec, le rendu est refusé et les erreurs sont affichées.
2. **Tests cachés** :
   - pour les programmes : comparaison exacte de la sortie standard et du
     code de retour, sur plusieurs jeux d'arguments (cas du sujet + cas
     limites) ;
   - pour les fonctions : un harnais C appelle la fonction sur plusieurs
     entrées et compare la sortie à celle de la solution de référence.
3. **Norminette** : si elle est installée, ses remarques sont affichées à
   titre informatif (elles ne bloquent pas).
4. Si tout passe : le niveau est validé, le dossier de l'exercice est
   conservé et marqué `.validated`, et l'exercice du niveau suivant est tiré.
5. Si un test échoue : l'exercice reste en cours, les détails du premier
   échec sont affichés, et le chrono continue.

La comparaison est faite **octet par octet**. Les caractères invisibles sont
rendus explicitement (`\0`, `\t`, `\r`, `\xNN`) et, en cas de différence,
un diagnostic hexadécimal indique le premier octet divergent.

Un exercice déjà validé ne peut pas être rejoué dans la même session.
Une session échouée ou terminée reste consultable ; pour recommencer :

```bash
./exam42 start --force
```

### Compilation plus souple

Si tu veux désactiver `-Werror` (par exemple pour des paramètres non
utilisés), lance les commandes avec :

```bash
EXAM42_NO_WERROR=1 ./exam42 grademe
```

Tu peux aussi choisir le compilateur :

```bash
CC=clang ./exam42 grademe
```

---

## Tous les exercices par niveau

Le fichier **[EXERCICES.md](EXERCICES.md)** contient les 58 exercices
classés par niveau, avec un lien vers une fiche complète pour chacun
(`exercises/level-N/nom.md`) : traduction française, original anglais,
prototype, fonctions autorisées et exemples.

Répartition :

| Niveau | Exercices |
|--------|-----------|
| 1 | 12 |
| 2 | 20 |
| 3 | 15 |
| 4 | 11 |
| **Total** | **58** |

En terminal :

```bash
./exam42 list          # tout
./exam42 list 2        # niveau 2 seulement
./exam42 show inter    # sujet complet de `inter`
```

---

## Structure du projet

```
Grademe/
├── exam42                       # lanceur (commande à utiliser)
├── programme/                   # tout le programme exam42
│   ├── exam42.py                # simulateur (session, chrono, grademe)
│   ├── data/rank02.json         # 58 sujets (texte original + exemples)
│   ├── data/translations_fr.json # traductions françaises
│   ├── EXERCICES.md             # index par niveau
│   ├── exercises/               # une fiche Markdown par exercice
│   │   ├── level-1/
│   │   ├── level-2/
│   │   ├── level-3/
│   │   └── level-4/
│   ├── tests/
│   │   ├── specs.json           # type d'exercice + cas de test
│   │   ├── refs/                # solutions de référence (SPOILER)
│   │   ├── harness/             # harnais C des exercices de fonctions
│   │   └── headers/             # ft_list.h, list.h, flood_fill.h
│   ├── tools/
│   │   ├── build_docs.py        # régénère EXERCICES.md et exercises/
│   │   ├── scrape_rank02.py     # met à jour data/rank02.json
│   │   └── selftest.py          # auto-test des 58 exercices
│   └── src/data.js              # données brutes du site
├── session/                     # session courante
│   ├── state.json
│   ├── subject.txt              # sujet courant
│   ├── rendu/
│   │   ├── first_word/          # un dossier par exercice
│   │   │   ├── first_word.c
│   │   │   └── subject.txt
│   │   ├── ft_strlen/
│   │   └── ...
│   └── .exam/                   # compilation interne
└── archive/                     # anciennes sessions archivées
```

Chaque exercice travaille dans son propre dossier
`session/rendu/<nom_exercice>/`. Quand tu passes au niveau suivant, **le
dossier précédent reste en place** : tu peux relire tes anciens fichiers.
Un fichier `.validated` est ajouté dans les dossiers validés.

Les dossiers `session/` et `archive/` sont créés à l'usage. Les sessions
précédentes sont déplacées dans `archive/` (par `start --force` ou `reset`).

### Fichiers fournis

Certains sujets demandent un header. Le simulateur le place directement
dans `session/rendu/<exercice>/` pour que tu puisses te concentrer sur le
code :

- `ft_list.h` pour `ft_list_size`, `ft_list_foreach`, `ft_list_remove_if` ;
- `list.h` pour `sort_list` ;
- `flood_fill.h` pour `flood_fill`.

Pour `do_op`, le fichier attendu est `do_op.c` ; mets tout le programme
dans ce fichier (pas de fichiers `.c` supplémentaires).

---

## Mise à jour des sujets

```bash
python3 programme/tools/scrape_rank02.py   # retélécharge data.js (Node.js requis)
python3 programme/tools/build_docs.py      # régénère les fiches Markdown
```

Le simulateur lit `data/rank02.json`, `data/translations_fr.json` et
`tests/specs.json`. Si le site ajoute de nouveaux exercices, il faudra ajouter
leurs tests dans `tests/refs/`, `tests/harness/` et `tests/specs.json` pour
qu'ils soient utilisables par `grademe`, ainsi que leur traduction dans
`data/translations_fr.json`.

---

## Limites assumées

- Les tests sont **locaux** : ils ne remplacent pas le vrai grader de 42.
- Un exercice est validé sur la sortie standard et le code de retour ;
  les fuites mémoire ne sont pas détectées.
- La norminette est informative, pas éliminatoire.
- Le chrono est vérifié au début de chaque commande ; il ne s'affiche pas
  en temps réel pendant que tu écris ton code.
- Les solutions de référence sont présentes dans `tests/refs/` : ne les
  ouvre pas si tu veux t'entraîner dans les conditions réelles.
- Les traductions françaises sont non officielles ; en cas de doute, le texte
  anglais de 42 fait foi (`--en`).
