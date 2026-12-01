# hidenp

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `hidenp.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : hidenp
Fichiers attendus : hidenp.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme appelé hidenp qui prend deux chaînes et affiche 1 suivi d'un
retour à la ligne si la première chaîne est cachée dans la seconde, sinon
affiche 0 suivi d'un retour à la ligne.

Soient s1 et s2 des chaînes. On dit que s1 est cachée dans s2 s'il est possible
de trouver chaque caractère de s1 dans s2, dans le même ordre que dans s1. La
chaîne vide est également cachée dans n'importe quelle chaîne.

Si le nombre de paramètres n'est pas 2, le programme affiche un retour à la
ligne.

Exemples :

$>./hidenp "fgex.;" "tyf34gdgf;'ektufjhgdgex.;.;rtjynur6" | cat -e
1$
$>./hidenp "abc" "2altrb53c.sse" | cat -e
1$
$>./hidenp "abc" "btarc" | cat -e
0$
$>./hidenp | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : hidenp
Expected files   : hidenp.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program named hidenp that takes two strings and displays 1
followed by a newline if the first string is hidden in the second one,
otherwise displays 0 followed by a newline.

Let s1 and s2 be strings. We say that s1 is hidden in s2 if it's possible to
find each character from s1 in s2, in the same order as they appear in s1.
Also, the empty string is hidden in any string.

If the number of parameters is not 2, the program displays a newline.

Examples :

$>./hidenp "fgex.;" "tyf34gdgf;'ektufjhgdgex.;.;rtjynur6" | cat -e
1$
$>./hidenp "abc" "2altrb53c.sse" | cat -e
1$
$>./hidenp "abc" "btarc" | cat -e
0$
$>./hidenp | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./hidenp "fgex.;" "tyf34gdgf;'ektufjhgdgex.;.;rtjynur6"
1$
```

```console
$> ./hidenp "abc" "2altrb53c.sse"
1$
```

```console
$> ./hidenp "abc" "btarc"
0$
```

```console
$> ./hidenp
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
