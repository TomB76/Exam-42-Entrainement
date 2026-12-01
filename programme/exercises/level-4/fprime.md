# fprime

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `fprime.c`
- **Contraintes** : Fonctions autorisées : printf, atoi

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : fprime
Fichiers attendus : fprime.c
Fonctions autorisées : printf, atoi
--------------------------------------------------------------------------------

Écris un programme qui prend un int positif et affiche ses facteurs premiers sur
la sortie standard, suivi d'un retour à la ligne.

Les facteurs doivent être affichés par ordre croissant et séparés par '*', de
sorte que l'expression affichée donne le bon résultat.

Si le nombre de paramètres n'est pas 1, affiche simplement un retour à la ligne.

L'entrée, quand il y en a une, sera valide.

Exemples :

$> ./fprime 225225 | cat -e
3*3*5*5*7*11*13$
$> ./fprime 8333325 | cat -e
3*3*5*5*7*11*13*37$
$> ./fprime 9539 | cat -e
9539$
$> ./fprime 804577 | cat -e
804577$
$> ./fprime 42 | cat -e
2*3*7$
$> ./fprime 1 | cat -e
1$
$> ./fprime | cat -e
$
$> ./fprime 42 21 | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : fprime
Expected files   : fprime.c
Allowed functions: printf, atoi
--------------------------------------------------------------------------------

Write a program that takes a positive int and displays its prime factors on the
standard output, followed by a newline.

Factors must be displayed in ascending order and separated by '*', so that
the expression in the output gives the right result.

If the number of parameters is not 1, simply display a newline.

The input, when there is one, will be valid.

Examples:

$> ./fprime 225225 | cat -e
3*3*5*5*7*11*13$
$> ./fprime 8333325 | cat -e
3*3*5*5*7*11*13*37$
$> ./fprime 9539 | cat -e
9539$
$> ./fprime 804577 | cat -e
804577$
$> ./fprime 42 | cat -e
2*3*7$
$> ./fprime 1 | cat -e
1$
$> ./fprime | cat -e
$
$> ./fprime 42 21 | cat -e
$
```

</details>

## Exemples

```console
$> ./fprime 225225
3*3*5*5*7*11*13$
```

```console
$> ./fprime 8333325
3*3*5*5*7*11*13*37$
```

```console
$> ./fprime 9539
9539$
```

```console
$> ./fprime 804577
804577$
```

```console
$> ./fprime 42
2*3*7$
```

```console
$> ./fprime 1
1$
```

```console
$> ./fprime
(nouvelle ligne seulement)
```

```console
$> ./fprime 42 21
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
