# print_hex

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `print_hex.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : print_hex
Fichiers attendus : print_hex.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend un nombre positif (ou zéro) exprimé en base 10, et
l'affiche en base 16 (lettres minuscules) suivi d'un retour à la ligne.

Si le nombre de paramètres n'est pas 1, le programme affiche un retour à la
ligne.

Exemples :

$> ./print_hex "10" | cat -e
a$
$> ./print_hex "255" | cat -e
ff$
$> ./print_hex "5156454" | cat -e
4eae66$
$> ./print_hex | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : print_hex
Expected files   : print_hex.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a positive (or zero) number expressed in base 10,
and displays it in base 16 (lowercase letters) followed by a newline.

If the number of parameters is not 1, the program displays a newline.

Examples:

$> ./print_hex "10" | cat -e
a$
$> ./print_hex "255" | cat -e
ff$
$> ./print_hex "5156454" | cat -e
4eae66$
$> ./print_hex | cat -e
$
```

</details>

## Exemples

```console
$> ./print_hex "10"
a$
```

```console
$> ./print_hex "255"
ff$
```

```console
$> ./print_hex "5156454"
4eae66$
```

```console
$> ./print_hex
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
