# wdmatch

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `wdmatch.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : wdmatch
Fichiers attendus : wdmatch.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend deux chaînes et vérifie s'il est possible
d'écrire la première chaîne avec les caractères de la seconde, en respectant
l'ordre dans lequel ces caractères apparaissent dans la seconde.

Si c'est possible, le programme affiche la chaîne, suivie d'un \n, sinon il
affiche simplement un \n.

Si le nombre d'arguments n'est pas 2, le programme affiche un \n.

Exemples :

$>./wdmatch "faya" "fgvvfdxcacpolhyghbreda" | cat -e
faya$
$>./wdmatch "faya" "fgvvfdxcacpolhyghbred" | cat -e
$
$>./wdmatch "quarante deux" "qfqfsudf arzgsayns tsregfdgs sjytdekuoixq " | cat -e
quarante deux$
$>./wdmatch "error" rrerrrfiiljdfxjyuifrrvcoojh | cat -e
$
$>./wdmatch | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : wdmatch
Expected files   : wdmatch.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and checks whether it's possible to
write the first string with characters from the second string, while respecting
the order in which these characters appear in the second string.

If it's possible, the program displays the string, followed by a \n, otherwise
it simply displays a \n.

If the number of arguments is not 2, the program displays a \n.

Examples:

$>./wdmatch "faya" "fgvvfdxcacpolhyghbreda" | cat -e
faya$
$>./wdmatch "faya" "fgvvfdxcacpolhyghbred" | cat -e
$
$>./wdmatch "quarante deux" "qfqfsudf arzgsayns tsregfdgs sjytdekuoixq " | cat -e
quarante deux$
$>./wdmatch "error" rrerrrfiiljdfxjyuifrrvcoojh | cat -e
$
$>./wdmatch | cat -e
$
```

</details>

## Exemples

```console
$> ./wdmatch "faya" "fgvvfdxcacpolhyghbreda"
faya$
```

```console
$> ./wdmatch "faya" "fgvvfdxcacpolhyghbred"
(nouvelle ligne seulement)
```

```console
$> ./wdmatch "quarante deux" "qfqfsudf arzgsayns tsregfdgs sjytdekuoixq "
quarante deux$
```

```console
$> ./wdmatch "error" rrerrrfiiljdfxjyuifrrvcoojh
(nouvelle ligne seulement)
```

```console
$> ./wdmatch
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
