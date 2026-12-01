# paramsum

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `paramsum.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : paramsum
Fichiers attendus : paramsum.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui affiche le nombre d'arguments qui lui sont passés, suivi
d'un retour à la ligne.

S'il n'y a aucun argument, affiche simplement 0 suivi d'un retour à la ligne.

Exemple :

$>./paramsum 1 2 3 5 7 24
6
$>./paramsum 6 12 24 | cat -e
3$
$>./paramsum | cat -e
0$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : paramsum
Expected files   : paramsum.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that displays the number of arguments passed to it, followed by
a newline.

If there are no arguments, just display a 0 followed by a newline.

Example:

$>./paramsum 1 2 3 5 7 24
6
$>./paramsum 6 12 24 | cat -e
3$
$>./paramsum | cat -e
0$
$>
```

</details>

## Exemples

```console
$> ./paramsum 1 2 3 5 7 24
6
```

```console
$> ./paramsum 6 12 24
3$
```

```console
$> ./paramsum
0$
```

---

[← Retour à la liste](../../EXERCICES.md)
