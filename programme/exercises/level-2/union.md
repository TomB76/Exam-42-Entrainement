# union

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `union.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : union
Fichiers attendus : union.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend deux chaînes et affiche, sans doublons, les
caractères qui apparaissent dans l'une ou l'autre des chaînes.

L'affichage se fera dans l'ordre où les caractères apparaissent dans la ligne
de commande, et sera suivi d'un \n.

Si le nombre d'arguments n'est pas 2, le programme affiche \n.

Exemple :

$>./union zpadinton "paqefwtdjetyiytjneytjoeyjnejeyj" | cat -e
zpadintoqefwjy$
$>./union ddf6vewg64f gtwthgdwthdwfteewhrtag6h4ffdhsd | cat -e
df6vewg4thras$
$>./union "rien" "cette phrase ne cache rien" | cat -e
rienct phas$
$>./union | cat -e
$
$>
$>./union "rien" | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : union
Expected files   : union.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and displays, without doubles, the
characters that appear in either one of the strings.

The display will be in the order characters appear in the command line, and
will be followed by a \n.

If the number of arguments is not 2, the program displays \n.

Example:

$>./union zpadinton "paqefwtdjetyiytjneytjoeyjnejeyj" | cat -e
zpadintoqefwjy$
$>./union ddf6vewg64f gtwthgdwthdwfteewhrtag6h4ffdhsd | cat -e
df6vewg4thras$
$>./union "rien" "cette phrase ne cache rien" | cat -e
rienct phas$
$>./union | cat -e
$
$>
$>./union "rien" | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./union zpadinton "paqefwtdjetyiytjneytjoeyjnejeyj"
zpadintoqefwjy$
```

```console
$> ./union ddf6vewg64f gtwthgdwthdwfteewhrtag6h4ffdhsd
df6vewg4thras$
```

```console
$> ./union "rien" "cette phrase ne cache rien"
rienct phas$
```

```console
$> ./union
(nouvelle ligne seulement)
```

```console
$> ./union "rien"
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
