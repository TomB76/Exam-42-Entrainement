# rstr_capitalizer

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `rstr_capitalizer.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : rstr_capitalizer
Fichiers attendus : rstr_capitalizer.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une ou plusieurs chaînes et, pour chaque argument,
met en majuscule le dernier caractère qui est une lettre de chaque mot et le
reste en minuscules, puis affiche le résultat suivi d'un \n.

Un mot est une section de chaîne délimitée par des espaces/tabulations ou par
le début/la fin de la chaîne. Si un mot ne contient qu'une seule lettre, elle
doit être mise en majuscule.

Une lettre est un caractère de l'ensemble [a-zA-Z].

S'il n'y a aucun paramètre, affiche \n.

Exemples :

$> ./rstr_capitalizer | cat -e
$
$> ./rstr_capitalizer "a FiRSt LiTTlE TESt" | cat -e
A firsT littlE tesT$
$> ./rstr_capitalizer "SecONd teST A LITtle BiT   Moar comPLEX" "   But... This iS not THAT COMPLEX" "     Okay, this is the last 1239809147801 but not    the least    t" | cat -e
seconD tesT A littlE biT   moaR compleX$
   but... thiS iS noT thaT compleX$
     okay, thiS iS thE lasT 1239809147801 buT noT    thE leasT    T$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : rstr_capitalizer
Expected files   : rstr_capitalizer.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes one or more strings and, for each argument, puts
the last character that is a letter of each word in uppercase and the rest
in lowercase, then displays the result followed by a \n.

A word is a section of string delimited by spaces/tabs or the start/end of the
string. If a word has a single letter, it must be capitalized.

A letter is a character in the set [a-zA-Z]

If there are no parameters, display \n.

Examples:

$> ./rstr_capitalizer | cat -e
$
$> ./rstr_capitalizer "a FiRSt LiTTlE TESt" | cat -e
A firsT littlE tesT$
$> ./rstr_capitalizer "SecONd teST A LITtle BiT   Moar comPLEX" "   But... This iS not THAT COMPLEX" "     Okay, this is the last 1239809147801 but not    the least    t" | cat -e
seconD tesT A littlE biT   moaR compleX$
   but... thiS iS noT thaT compleX$
     okay, thiS iS thE lasT 1239809147801 buT noT    thE leasT    T$
$>
```

</details>

## Exemples

```console
$> ./rstr_capitalizer
(nouvelle ligne seulement)
```

```console
$> ./rstr_capitalizer "a FiRSt LiTTlE TESt"
A firsT littlE tesT$
```

```console
$> ./rstr_capitalizer "SecONd teST A LITtle BiT   Moar comPLEX" "   But... This iS not THAT COMPLEX" "     Okay, this is the last 1239809147801 but not    the least    t"
seconD tesT A littlE biT   moaR compleX$
but... thiS iS noT thaT compleX$
okay, thiS iS thE lasT 1239809147801 buT noT    thE leasT    T$
```

---

[← Retour à la liste](../../EXERCICES.md)
