# rostring

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `rostring.c`
- **Contraintes** : Fonctions autorisées : write, malloc, free

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : rostring
Fichiers attendus : rostring.c
Fonctions autorisées : write, malloc, free
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et affiche cette chaîne après l'avoir
fait tourner d'un mot vers la gauche.

Ainsi, le premier mot devient le dernier, et les autres restent dans le même
ordre.

Un "mot" est défini comme une partie de chaîne délimitée par des
espaces/tabulations, ou par le début/la fin de la chaîne.

Les mots seront séparés par un seul espace dans la sortie.

S'il y a moins d'un argument, le programme affiche \n.

Exemple :

$>./rostring "abc   " | cat -e
abc$
$>
$>./rostring "Que la      lumiere soit et la lumiere fut"
la lumiere soit et la lumiere fut Que
$>
$>./rostring "     AkjhZ zLKIJz , 23y"
zLKIJz , 23y AkjhZ
$>
$>./rostring "first" "2" "11000000"
first
$>
$>./rostring | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : rostring
Expected files   : rostring.c
Allowed functions: write, malloc, free
--------------------------------------------------------------------------------

Write a program that takes a string and displays this string after rotating it
one word to the left.

Thus, the first word becomes the last, and others stay in the same order.

A "word" is defined as a part of a string delimited either by spaces/tabs, or
by the start/end of the string.

Words will be separated by only one space in the output.

If there's less than one argument, the program displays \n.

Example:

$>./rostring "abc   " | cat -e
abc$
$>
$>./rostring "Que la      lumiere soit et la lumiere fut"
la lumiere soit et la lumiere fut Que
$>
$>./rostring "     AkjhZ zLKIJz , 23y"
zLKIJz , 23y AkjhZ
$>
$>./rostring "first" "2" "11000000"
first
$>
$>./rostring | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./rostring "abc   "
abc$
```

```console
$> ./rostring "Que la      lumiere soit et la lumiere fut"
la lumiere soit et la lumiere fut Que
```

```console
$> ./rostring "     AkjhZ zLKIJz , 23y"
zLKIJz , 23y AkjhZ
```

```console
$> ./rostring "first" "2" "11000000"
first
```

```console
$> ./rostring
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
