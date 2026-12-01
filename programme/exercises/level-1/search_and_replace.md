# search_and_replace

- **Rank** : 02
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : C
- **Fichier attendu** : `search_and_replace.c`
- **Contraintes** : Fonctions autorisées : write, exit

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : search_and_replace
Fichiers attendus : search_and_replace.c
Fonctions autorisées : write, exit
--------------------------------------------------------------------------------

Écris un programme appelé search_and_replace qui prend 3 arguments : le premier
est une chaîne dans laquelle remplacer une lettre (2e argument) par une autre
(3e argument).

Si le nombre d'arguments n'est pas 3, affiche simplement un retour à la ligne.

Si le deuxième argument n'est pas contenu dans le premier (la chaîne), le
programme réécrit simplement la chaîne suivie d'un retour à la ligne.

Exemples :
$>./search_and_replace "Papache est un sabre" "a" "o"
Popoche est un sobre
$>./search_and_replace "zaz" "art" "zul" | cat -e
$
$>./search_and_replace "zaz" "r" "u" | cat -e
zaz$
$>./search_and_replace "jacob" "a" "b" "c" "e" | cat -e
$
$>./search_and_replace "ZoZ eT Dovid oiME le METol." "o" "a" | cat -e
ZaZ eT David aiME le METal.$
$>./search_and_replace "wNcOre Un ExEmPle Pas Facilw a Ecrirw " "w" "e" | cat -e
eNcOre Un ExEmPle Pas Facile a Ecrire $
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : search_and_replace
Expected files   : search_and_replace.c
Allowed functions: write, exit
--------------------------------------------------------------------------------

Write a program called search_and_replace that takes 3 arguments, the first
arguments is a string in which to replace a letter (2nd argument) by
another one (3rd argument).

If the number of arguments is not 3, just display a newline.

If the second argument is not contained in the first one (the string)
then the program simply rewrites the string followed by a newline.

Examples:
$>./search_and_replace "Papache est un sabre" "a" "o"
Popoche est un sobre
$>./search_and_replace "zaz" "art" "zul" | cat -e
$
$>./search_and_replace "zaz" "r" "u" | cat -e
zaz$
$>./search_and_replace "jacob" "a" "b" "c" "e" | cat -e
$
$>./search_and_replace "ZoZ eT Dovid oiME le METol." "o" "a" | cat -e
ZaZ eT David aiME le METal.$
$>./search_and_replace "wNcOre Un ExEmPle Pas Facilw a Ecrirw " "w" "e" | cat -e
eNcOre Un ExEmPle Pas Facile a Ecrire $
```

</details>

## Exemples

```console
$> ./search_and_replace "Papache est un sabre" "a" "o"
Popoche est un sobre
```

```console
$> ./search_and_replace "zaz" "art" "zul"
(nouvelle ligne seulement)
```

```console
$> ./search_and_replace "zaz" "r" "u"
zaz$
```

```console
$> ./search_and_replace "jacob" "a" "b" "c" "e"
(nouvelle ligne seulement)
```

```console
$> ./search_and_replace "ZoZ eT Dovid oiME le METol." "o" "a"
ZaZ eT David aiME le METal.$
```

```console
$> ./search_and_replace "wNcOre Un ExEmPle Pas Facilw a Ecrirw " "w" "e"
eNcOre Un ExEmPle Pas Facile a Ecrire $
```

---

[← Retour à la liste](../../EXERCICES.md)
