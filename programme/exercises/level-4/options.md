# options

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `options.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : options
Fichiers attendus : *.c *.h
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend un nombre indéfini d'arguments pouvant être
considérés comme des options et affiche sur la sortie standard une
représentation de ces options sous forme de groupes d'octets, suivie d'un
retour à la ligne.

Une option est un argument qui commence par un '-' et contient un ou plusieurs
caractères parmi : abcdefghijklmnopqrstuvwxyz

Toutes les options sont stockées dans un seul int et chaque option représente
un bit de cet int, disposé comme suit :

00000000 00000000 00000000 00000000
******zy xwvutsrq ponmlkji hgfedcba

Lancer le programme sans arguments ou avec le drapeau '-h' activé doit afficher
l'utilisation sur la sortie standard, comme montré dans les exemples ci-dessous.

Une option invalide doit afficher "Invalid Option" suivi d'un retour à la ligne.

Exemples :
$>./options
options: abcdefghijklmnopqrstuvwxyz
$>./options -abc -ijk
00000000 00000000 00000111 00000111
$>./options -z
00000010 00000000 00000000 00000000
$>./options -abc -hijk
options: abcdefghijklmnopqrstuvwxyz
$>./options -%
Invalid Option
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : options
Expected files   : *.c *.h
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes an undefined number of arguments which could be
considered as options and writes on standard output a representation of those
options as groups of bytes followed by a newline.

An option is an argument that begins by a '-' and have multiple characters
which could be : abcdefghijklmnopqrstuvwxyz

All options are stocked in a single int and each options represents a bit of that
int, and should be stocked like this :

00000000 00000000 00000000 00000000
******zy xwvutsrq ponmlkji hgfedcba

Launch the program without arguments or with the '-h' flag activated must print
an usage on the standard output, as shown in the following examples.

A wrong option must print "Invalid Option" followed by a newline.

Examples :
$>./options
options: abcdefghijklmnopqrstuvwxyz
$>./options -abc -ijk
00000000 00000000 00000111 00000111
$>./options -z
00000010 00000000 00000000 00000000
$>./options -abc -hijk
options: abcdefghijklmnopqrstuvwxyz
$>./options -%
Invalid Option
$>
```

</details>

## Exemples

```console
$> ./options
options: abcdefghijklmnopqrstuvwxyz
```

```console
$> ./options -abc -ijk
00000000 00000000 00000111 00000111
```

```console
$> ./options -z
00000010 00000000 00000000 00000000
```

```console
$> ./options -abc -hijk
options: abcdefghijklmnopqrstuvwxyz
```

```console
$> ./options -%
Invalid Option
```

---

[← Retour à la liste](../../EXERCICES.md)
