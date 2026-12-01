# expand_str

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `expand_str.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : expand_str
Fichiers attendus : expand_str.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et l'affiche avec exactement trois
espaces entre chaque mot, sans espace ni tabulation au début ou à la fin,
suivie d'un retour à la ligne.

Un mot est une section de chaîne délimitée par des espaces/tabulations, ou par
le début/la fin de la chaîne.

Si le nombre de paramètres n'est pas 1, ou s'il n'y a aucun mot, affiche
simplement un retour à la ligne.

Exemples :

$> ./expand_str "See? It's easy to print the same thing" | cat -e
See?   It's   easy   to   print   the   same   thing$
$> ./expand_str " this        time it      will     be    more complex  " | cat -e
this   time   it   will   be   more   complex$
$> ./expand_str "No S*** Sherlock..." "nAw S*** ShErLaWQ..." | cat -e
$
$> ./expand_str "" | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : expand_str
Expected files   : expand_str.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it with exactly three spaces
between each word, with no spaces or tabs either at the beginning or the end,
followed by a newline.

A word is a section of string delimited either by spaces/tabs, or by the
start/end of the string.

If the number of parameters is not 1, or if there are no words, simply display
a newline.

Examples:

$> ./expand_str "See? It's easy to print the same thing" | cat -e
See?   It's   easy   to   print   the   same   thing$
$> ./expand_str " this        time it      will     be    more complex  " | cat -e
this   time   it   will   be   more   complex$
$> ./expand_str "No S*** Sherlock..." "nAw S*** ShErLaWQ..." | cat -e
$
$> ./expand_str "" | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./expand_str "See? It's easy to print the same thing"
See?   It's   easy   to   print   the   same   thing$
```

```console
$> ./expand_str " this        time it      will     be    more complex  "
this   time   it   will   be   more   complex$
```

```console
$> ./expand_str "No S*** Sherlock..." "nAw S*** ShErLaWQ..."
(nouvelle ligne seulement)
```

```console
$> ./expand_str ""
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
