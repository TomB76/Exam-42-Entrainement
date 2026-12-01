# inter

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `inter.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : inter
Fichiers attendus : inter.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend deux chaînes et affiche, sans doublons, les
caractères qui apparaissent dans les deux chaînes, dans l'ordre où ils
apparaissent dans la première.

L'affichage sera suivi d'un \n.

Si le nombre d'arguments n'est pas 2, le programme affiche \n.

Exemples :

$>./inter "padinton" "paqefwtdjetyiytjneytjoeyjnejeyj" | cat -e
padinto$
$>./inter dddf6vewg64f gtwthgdwthdwgefewehgwrekhwjwi | cat -e
dfewg$
$>./inter "rien" "cettephrasenecomparerien" | cat -e
rien$
$>./inter | cat -e
$
$>
$>./inter "rien" | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : inter
Expected files   : inter.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and displays, without doubles, the
characters that appear in both strings, in the order they appear in the first
one.

The display will be followed by a \n.

If the number of arguments is not 2, the program displays \n.

Examples:

$>./inter "padinton" "paqefwtdjetyiytjneytjoeyjnejeyj" | cat -e
padinto$
$>./inter dddf6vewg64f gtwthgdwthdwgefewehgwrekhwjwi | cat -e
dfewg$
$>./inter "rien" "cettephrasenecomparerien" | cat -e
rien$
$>./inter | cat -e
$
$>
$>./inter "rien" | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./inter "padinton" "paqefwtdjetyiytjneytjoeyjnejeyj"
padinto$
```

```console
$> ./inter dddf6vewg64f gtwthgdwthdwgefewehgwrekhwjwi
dfewg$
```

```console
$> ./inter "rien" "cettephrasenecomparerien"
rien$
```

```console
$> ./inter
(nouvelle ligne seulement)
```

```console
$> ./inter "rien"
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
