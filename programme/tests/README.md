# Tests internes du simulateur

> **Spoiler** : `refs/` contient des solutions complètes. Ne l'ouvre pas si
> tu veux t'entraîner dans les conditions de l'examen.

## Organisation

| Dossier | Rôle |
|---------|------|
| `specs.json` | pour chaque exercice : type (`program` / `function`), fichiers attendus, cas d'argument ou harnais |
| `refs/` | solutions de référence, compilées à la volée par `grademe` |
| `harness/` | `main` de test pour les exercices de fonctions |
| `headers/` | headers fournis dans `session/rendu/<exercice>/` (`ft_list.h`, `list.h`, `flood_fill.h`) |

## Comment `grademe` teste un exercice

### Exercice de type programme

1. Compile `session/rendu/<exercice>/<fichier>.c` ;
2. compile `refs/<fichier>.c` ;
3. exécute les deux binaires avec chaque jeu d'arguments de `specs.json` ;
4. compare la sortie standard **octet par octet** et le code de retour.

### Exercice de type fonction

1. Compile `session/rendu/<exercice>/<fichier>.c` + `harness/<harnais>.c` ;
2. compile `refs/<fichier>.c` + le même harnais ;
3. exécute les deux binaires ;
4. compare la sortie standard du harnais.

Le harnais appelle la fonction sur plusieurs entrées, imprime les résultats
et des étiquettes de cas. Une différence est affichée sous forme de diff.

## Ajouter un exercice

1. Ajouter le sujet dans `data/rank02.json` (ou lancer
   `python3 programme/tools/scrape_rank02.py`).
2. Ajouter `tests/refs/<nom>.c` (et un header dans `tests/headers/` si besoin).
3. Pour une fonction, ajouter `tests/harness/<nom>.c`.
4. Ajouter l'entrée correspondante dans `tests/specs.json`.
5. Ajouter la traduction française dans `data/translations_fr.json`.
6. Lancer `python3 programme/tools/selftest.py` : les 58 (ou plus) références
   doivent être validées.
7. Régénérer la documentation : `python3 programme/tools/build_docs.py`.

## Auto-test

```bash
python3 programme/tools/selftest.py
```

Le script utilise un dossier temporaire et ne touche pas à `session/`.
