# first_word

- **Rank** : 02
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : C
- **Fichier attendu** : `first_word.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : first_word
Fichiers attendus : first_word.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et affiche son premier mot, suivi d'un
retour à la ligne.

Un mot est une section de chaîne délimitée par des espaces/tabulations ou par le
début/la fin de la chaîne.

Si le nombre de paramètres n'est pas 1, ou s'il n'y a aucun mot, affiche
simplement un retour à la ligne.

Exemples :

$> ./first_word "FOR PONY" | cat -e
FOR$
$> ./first_word "this        ...    is sparta, then again, maybe    not" | cat -e
this$
$> ./first_word "   " | cat -e
$
$> ./first_word "a" "b" | cat -e
$
$> ./first_word "  lorem,ipsum  " | cat -e
lorem,ipsum$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : first_word
Expected files   : first_word.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays its first word, followed by a
newline.

A word is a section of string delimited by spaces/tabs or by the start/end of
the string.

If the number of parameters is not 1, or if there are no words, simply display
a newline.

Examples:

$> ./first_word "FOR PONY" | cat -e
FOR$
$> ./first_word "this        ...    is sparta, then again, maybe    not" | cat -e
this$
$> ./first_word "   " | cat -e
$
$> ./first_word "a" "b" | cat -e
$
$> ./first_word "  lorem,ipsum  " | cat -e
lorem,ipsum$
$>
```

</details>

## Exemples

```console
$> ./first_word "FOR PONY"
FOR$
```

```console
$> ./first_word "this        ...    is sparta, then again, maybe    not"
this$
```

```console
$> ./first_word "   "
(nouvelle ligne seulement)
```

```console
$> ./first_word "a" "b"
(nouvelle ligne seulement)
```

```console
$> ./first_word "  lorem,ipsum  "
lorem,ipsum$
```

---

[← Retour à la liste](../../EXERCICES.md)
