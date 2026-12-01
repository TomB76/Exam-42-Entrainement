# rev_wstr

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `rev_wstr.c`
- **Contraintes** : Fonctions autorisées : write, malloc, free

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : rev_wstr
Fichiers attendus : rev_wstr.c
Fonctions autorisées : write, malloc, free
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne en paramètre et affiche ses mots dans
l'ordre inverse.

Un "mot" est une partie de la chaîne délimitée par des espaces et/ou des
tabulations, ou par le début/la fin de la chaîne.

Si le nombre de paramètres est différent de 1, le programme affichera '\n'.

Dans les paramètres qui seront testés, il n'y aura pas d'espaces
"supplémentaires" (c'est-à-dire qu'il n'y aura pas d'espaces au début ou à la
fin de la chaîne, et les mots seront toujours séparés par exactement un espace).

Exemples :

$> ./rev_wstr "You hate people! But I love gatherings. Isn't it ironic?" | cat -e
ironic? it Isn't gatherings. love I But people! hate You$
$>./rev_wstr "abcdefghijklm"
abcdefghijklm
$> ./rev_wstr "Wingardium Leviosa" | cat -e
Leviosa Wingardium$
$> ./rev_wstr | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : rev_wstr
Expected files   : rev_wstr.c
Allowed functions: write, malloc, free
--------------------------------------------------------------------------------

Write a program that takes a string as a parameter, and prints its words in
reverse order.

A "word" is a part of the string bounded by spaces and/or tabs, or the
begin/end of the string.

If the number of parameters is different from 1, the program will display
'\n'.

In the parameters that are going to be tested, there won't be any "additional"
spaces (meaning that there won't be additionnal spaces at the beginning or at
the end of the string, and words will always be separated by exactly one space).

Examples:

$> ./rev_wstr "You hate people! But I love gatherings. Isn't it ironic?" | cat -e
ironic? it Isn't gatherings. love I But people! hate You$
$>./rev_wstr "abcdefghijklm"
abcdefghijklm
$> ./rev_wstr "Wingardium Leviosa" | cat -e
Leviosa Wingardium$
$> ./rev_wstr | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./rev_wstr "You hate people! But I love gatherings. Isn't it ironic?"
ironic? it Isn't gatherings. love I But people! hate You$
```

```console
$> ./rev_wstr "abcdefghijklm"
abcdefghijklm
```

```console
$> ./rev_wstr "Wingardium Leviosa"
Leviosa Wingardium$
```

```console
$> ./rev_wstr
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
