# rev_print

- **Rank** : 02
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : C
- **Fichier attendu** : `rev_print.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : rev_print
Fichiers attendus : rev_print.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et affiche la chaîne à l'envers,
suivie d'un retour à la ligne.

Si le nombre de paramètres n'est pas 1, le programme affiche un retour à la
ligne.

Exemples :

$> ./rev_print "zaz" | cat -e
zaz$
$> ./rev_print "dub0 a POIL" | cat -e
LIOP a 0bud$
$> ./rev_print | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : rev_print
Expected files   : rev_print.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string, and displays the string in reverse
followed by a newline.

If the number of parameters is not 1, the program displays a newline.

Examples:

$> ./rev_print "zaz" | cat -e
zaz$
$> ./rev_print "dub0 a POIL" | cat -e
LIOP a 0bud$
$> ./rev_print | cat -e
$
```

</details>

## Exemples

```console
$> ./rev_print "zaz"
zaz$
```

```console
$> ./rev_print "dub0 a POIL"
LIOP a 0bud$
```

```console
$> ./rev_print
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
