# last_word

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `last_word.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : last_word
Fichiers attendus : last_word.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et affiche son dernier mot suivi d'un
\n.

Un mot est une section de chaîne délimitée par des espaces/tabulations ou par
le début/la fin de la chaîne.

Si le nombre de paramètres n'est pas 1, ou s'il n'y a aucun mot, affiche un
retour à la ligne.

Exemple :

$> ./last_word "FOR PONY" | cat -e
PONY$
$> ./last_word "this        ...       is sparta, then again, maybe    not" | cat -e
not$
$> ./last_word "   " | cat -e
$
$> ./last_word "a" "b" | cat -e
$
$> ./last_word "  lorem,ipsum  " | cat -e
lorem,ipsum$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : last_word
Expected files   : last_word.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays its last word followed by a \n.

A word is a section of string delimited by spaces/tabs or by the start/end of
the string.

If the number of parameters is not 1, or there are no words, display a newline.

Example:

$> ./last_word "FOR PONY" | cat -e
PONY$
$> ./last_word "this        ...       is sparta, then again, maybe    not" | cat -e
not$
$> ./last_word "   " | cat -e
$
$> ./last_word "a" "b" | cat -e
$
$> ./last_word "  lorem,ipsum  " | cat -e
lorem,ipsum$
$>
```

</details>

## Exemples

```console
$> ./last_word "FOR PONY"
PONY$
```

```console
$> ./last_word "this        ...       is sparta, then again, maybe    not"
not$
```

```console
$> ./last_word "   "
(nouvelle ligne seulement)
```

```console
$> ./last_word "a" "b"
(nouvelle ligne seulement)
```

```console
$> ./last_word "  lorem,ipsum  "
lorem,ipsum$
```

---

[← Retour à la liste](../../EXERCICES.md)
