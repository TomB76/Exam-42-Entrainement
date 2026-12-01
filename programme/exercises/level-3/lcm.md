# lcm

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `lcm.c`
- **Contraintes** : Fonctions autorisées : aucune

## Prototype

```c
unsigned int lcm(unsigned int a, unsigned int b);
```

## Sujet (français)

```text
Nom du sujet      : lcm
Fichiers attendus : lcm.c
Fonctions autorisées : aucune
--------------------------------------------------------------------------------

Écris une fonction qui prend deux unsigned int en paramètres et renvoie le
PPCM calculé de ces paramètres.

Le PPCM (Plus Petit Commun Multiple) de deux entiers non nuls est le plus petit
entier positif divisible par les deux entiers.

Un PPCM peut être calculé de deux façons :

- Tu peux calculer tous les multiples de chaque entier jusqu'à obtenir un
multiple commun autre que 0

- Tu peux utiliser le PGCD (Plus Grand Commun Diviseur) de ces deux entiers et
calculer ainsi :

	PPCM(x, y) = | x * y | / PGCD(x, y)

  | x * y | signifie "valeur absolue du produit de x par y"

Si au moins un entier est nul, le PPCM vaut 0.

Ta fonction doit être prototypée ainsi :

  unsigned int    lcm(unsigned int a, unsigned int b);
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : lcm
Expected files   : lcm.c
Allowed functions:
--------------------------------------------------------------------------------

Write a function who takes two unsigned int as parameters and returns the
computed LCM of those parameters.

LCM (Lowest Common Multiple) of two non-zero integers is the smallest postive
integer divisible by the both integers.

A LCM can be calculated in two ways:

- You can calculate every multiples of each integers until you have a common
multiple other than 0

- You can use the HCF (Highest Common Factor) of these two integers and
calculate as follows:

	LCM(x, y) = | x * y | / HCF(x, y)

  | x * y | means "Absolute value of the product of x by y"

If at least one integer is null, LCM is equal to 0.

Your function must be prototyped as follows:

  unsigned int    lcm(unsigned int a, unsigned int b);
```

</details>

## Exemples

```console
$> You can calculate every multiples of each integers until you have a common
```

```console
$> You can use the HCF (Highest Common Factor) of these two integers and
```

---

[← Retour à la liste](../../EXERCICES.md)
