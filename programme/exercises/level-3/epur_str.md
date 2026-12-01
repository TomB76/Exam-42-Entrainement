# epur_str

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `epur_str.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : epur_str
Fichiers attendus : epur_str.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et affiche cette chaîne avec exactement
un espace entre les mots, sans espace ni tabulation au début ou à la fin,
suivie d'un \n.

Un "mot" est défini comme une partie de chaîne délimitée par des
espaces/tabulations, ou par le début/la fin de la chaîne.

Si le nombre d'arguments n'est pas 1, ou s'il n'y a aucun mot à afficher, le
programme affiche \n.

Exemple :

$> ./epur_str "See? It's easy to print the same thing" | cat -e
See? It's easy to print the same thing$
$> ./epur_str " this        time it      will     be    more complex  . " | cat -e
this time it will be more complex .$
$> ./epur_str "No S*** Sherlock..." "nAw S*** ShErLaWQ..." | cat -e
$
$> ./epur_str "" | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : epur_str
Expected files   : epur_str.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string, and displays this string with exactly one
space between words, with no spaces or tabs either at the beginning or the end,
followed by a \n.

A "word" is defined as a part of a string delimited either by spaces/tabs, or
by the start/end of the string.

If the number of arguments is not 1, or if there are no words to display, the
program displays \n.

Example:

$> ./epur_str "See? It's easy to print the same thing" | cat -e
See? It's easy to print the same thing$
$> ./epur_str " this        time it      will     be    more complex  . " | cat -e
this time it will be more complex .$
$> ./epur_str "No S*** Sherlock..." "nAw S*** ShErLaWQ..." | cat -e
$
$> ./epur_str "" | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./epur_str "See? It's easy to print the same thing"
See? It's easy to print the same thing$
```

```console
$> ./epur_str " this        time it      will     be    more complex  . "
this time it will be more complex .$
```

```console
$> ./epur_str "No S*** Sherlock..." "nAw S*** ShErLaWQ..."
(nouvelle ligne seulement)
```

```console
$> ./epur_str ""
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
