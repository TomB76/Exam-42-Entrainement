# Tests internes du simulateur

> **Spoiler** : `refs/` et `python_refs/` contiennent des solutions
> complètes. Ne les ouvre pas si tu veux t'entraîner dans les conditions de
> l'examen.

## Organisation

| Dossier | Rôle |
|---------|------|
| `specs.json` | tests C du Rank 02 : type, fichiers, cas d'argument ou harnais |
| `refs/` | solutions C de référence |
| `harness/` | `main` de test pour les fonctions C |
| `headers/` | headers C fournis dans `session/rendu/<exercice>/` |
| `python/runner.py` | harnais qui exécute les exemples d'un sujet Python |
| `python_refs/rank03...rank06/` | solutions Python de référence |

## Rank 02 (C)

### Programme

1. Compile `session/rendu/<exercice>/<fichier>.c` ;
2. compile `refs/<fichier>.c` ;
3. exécute les deux binaires avec chaque jeu d'arguments de `specs.json` ;
4. compare la sortie standard octet par octet et le code de retour.

### Fonction

1. Compile le rendu + `harness/<harnais>.c` ;
2. compile la référence + le même harnais ;
3. exécute et compare la sortie du harnais.

## Ranks 03 à 06 (Python)

1. `python/runner.py` importe le fichier de rendu ;
2. exécute chaque exemple du sujet (expression, ou suite d'instructions
   séparées par `;`) ;
3. compare la valeur retournée à la sortie attendue ;
4. affiche le détail des cas en échec.

Les solutions de `python_refs/` servent uniquement à l'auto-test et à la
vérification des exemples ; elles ne sont pas utilisées pour corriger un
rendu.

## Ajouter un exercice

1. Ajouter le sujet dans `data/rankXX.json` (ou lancer
   `python3 programme/tools/scrape_ranks.py`).
2. Pour le Rank 02 :
   - ajouter `tests/refs/<nom>.c` (et un header si besoin) ;
   - pour une fonction, ajouter `tests/harness/<nom>.c` ;
   - ajouter l'entrée dans `tests/specs.json`.
3. Pour les ranks Python :
   - ajouter `tests/python_refs/rankXX/<fichier>.py` ;
   - vérifier que les exemples du sujet passent.
4. Pour le Rank 02, ajouter la traduction dans
   `data/translations_fr.json` si nécessaire.
5. Lancer `python3 programme/tools/selftest.py`.
6. Régénérer la documentation : `python3 programme/tools/build_docs.py`.

## Auto-test

```bash
python3 programme/tools/selftest.py
```

Le script utilise un dossier temporaire et ne touche pas à `session/`. Il
vérifie les 96 exercices et un examen complet pour chacun des 5 ranks.
