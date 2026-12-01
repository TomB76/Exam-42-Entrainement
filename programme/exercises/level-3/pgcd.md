# pgcd

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `pgcd.c`
- **Contraintes** : Fonctions autorisées : printf, atoi, malloc, free

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : pgcd
Fichiers attendus : pgcd.c
Fonctions autorisées : printf, atoi, malloc, free
--------------------------------------------------------------------------------

Écris un programme qui prend deux chaînes représentant deux entiers strictement
positifs qui tiennent dans un int.

Affiche leur plus grand commun diviseur suivi d'un retour à la ligne (c'est
toujours un entier strictement positif).

Si le nombre de paramètres n'est pas 2, affiche un retour à la ligne.

Exemples :

$> ./pgcd 42 10 | cat -e
2$
$> ./pgcd 42 12 | cat -e
6$
$> ./pgcd 14 77 | cat -e
7$
$> ./pgcd 17 3 | cat -e
1$
$> ./pgcd | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : pgcd
Expected files   : pgcd.c
Allowed functions: printf, atoi, malloc, free
--------------------------------------------------------------------------------

Write a program that takes two strings representing two strictly positive
integers that fit in an int.

Display their highest common denominator followed by a newline (It's always a
strictly positive integer).

If the number of parameters is not 2, display a newline.

Examples:

$> ./pgcd 42 10 | cat -e
2$
$> ./pgcd 42 12 | cat -e
6$
$> ./pgcd 14 77 | cat -e
7$
$> ./pgcd 17 3 | cat -e
1$
$> ./pgcd | cat -e
$
```

</details>

## Exemples

```console
$> ./pgcd 42 10
2$
```

```console
$> ./pgcd 42 12
6$
```

```console
$> ./pgcd 14 77
7$
```

```console
$> ./pgcd 17 3
1$
```

```console
$> ./pgcd
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
