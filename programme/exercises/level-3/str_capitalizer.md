# str_capitalizer

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `str_capitalizer.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : str_capitalizer
Fichiers attendus : str_capitalizer.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une ou plusieurs chaînes et, pour chaque argument,
met en majuscule le premier caractère de chaque mot (si c'est une lettre, bien
sûr), met le reste en minuscules, et affiche le résultat sur la sortie standard,
suivi d'un \n.

Un "mot" est défini comme une partie de chaîne délimitée par des
espaces/tabulations, ou par le début/la fin de la chaîne. Si un mot ne contient
qu'une seule lettre, elle doit être mise en majuscule.

S'il n'y a aucun argument, le programme doit afficher \n.

Exemple :

$> ./str_capitalizer | cat -e
$
$> ./str_capitalizer "a FiRSt LiTTlE TESt" | cat -e
A First Little Test$
$> ./str_capitalizer "__SecONd teST A LITtle BiT   Moar comPLEX" "   But... This iS not THAT COMPLEX" "     Okay, this is the last 1239809147801 but not    the least    t" | cat -e
__second Test A Little Bit   Moar Complex$
   But... This Is Not That Complex$
     Okay, This Is The Last 1239809147801 But Not    The Least    T$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : str_capitalizer
Expected files   : str_capitalizer.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes one or several strings and, for each argument,
capitalizes the first character of each word (If it's a letter, obviously),
puts the rest in lowercase, and displays the result on the standard output,
followed by a \n.

A "word" is defined as a part of a string delimited either by spaces/tabs, or
by the start/end of the string. If a word only has one letter, it must be
capitalized.

If there are no arguments, the progam must display \n.

Example:

$> ./str_capitalizer | cat -e
$
$> ./str_capitalizer "a FiRSt LiTTlE TESt" | cat -e
A First Little Test$
$> ./str_capitalizer "__SecONd teST A LITtle BiT   Moar comPLEX" "   But... This iS not THAT COMPLEX" "     Okay, this is the last 1239809147801 but not    the least    t" | cat -e
__second Test A Little Bit   Moar Complex$
   But... This Is Not That Complex$
     Okay, This Is The Last 1239809147801 But Not    The Least    T$
$>
```

</details>

## Exemples

```console
$> ./str_capitalizer
(nouvelle ligne seulement)
```

```console
$> ./str_capitalizer "a FiRSt LiTTlE TESt"
A First Little Test$
```

```console
$> ./str_capitalizer "__SecONd teST A LITtle BiT   Moar comPLEX" "   But... This iS not THAT COMPLEX" "     Okay, this is the last 1239809147801 but not    the least    t"
__second Test A Little Bit   Moar Complex$
But... This Is Not That Complex$
Okay, This Is The Last 1239809147801 But Not    The Least    T$
```

---

[← Retour à la liste](../../EXERCICES.md)
