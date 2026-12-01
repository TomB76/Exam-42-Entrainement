# add_prime_sum

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `add_prime_sum.c`
- **Contraintes** : Fonctions autorisées : write, exit

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : add_prime_sum
Fichiers attendus : add_prime_sum.c
Fonctions autorisées : write, exit
--------------------------------------------------------------------------------

Écris un programme qui prend un entier positif en argument et affiche la somme
de tous les nombres premiers inférieurs ou égaux à celui-ci, suivie d'un
retour à la ligne.

Si le nombre d'arguments n'est pas 1, ou si l'argument n'est pas un nombre
positif, affiche simplement 0 suivi d'un retour à la ligne.

Oui, les exemples sont corrects.

Exemples :

$>./add_prime_sum 5
10
$>./add_prime_sum 7 | cat -e
17$
$>./add_prime_sum | cat -e
0$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : add_prime_sum
Expected files   : add_prime_sum.c
Allowed functions: write, exit
--------------------------------------------------------------------------------

Write a program that takes a positive integer as argument and displays the sum
of all prime numbers inferior or equal to it followed by a newline.

If the number of arguments is not 1, or the argument is not a positive number,
just display 0 followed by a newline.

Yes, the examples are right.

Examples:

$>./add_prime_sum 5
10
$>./add_prime_sum 7 | cat -e
17$
$>./add_prime_sum | cat -e
0$
$>
```

</details>

## Exemples

```console
$> ./add_prime_sum 5
10
```

```console
$> ./add_prime_sum 7
17$
```

```console
$> ./add_prime_sum
0$
```

---

[← Retour à la liste](../../EXERCICES.md)
