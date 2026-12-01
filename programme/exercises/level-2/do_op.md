# do_op

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `do_op.c`
- **Contraintes** : Fonctions autorisées : atoi, printf, write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : do_op
Fichiers attendus : *.c, *.h
Fonctions autorisées : atoi, printf, write
--------------------------------------------------------------------------------

Écris un programme qui prend trois chaînes :
- La première et la troisième sont des représentations d'entiers signés en
  base 10 qui tiennent dans un int.
- La deuxième est un opérateur arithmétique parmi : + - * / %

Le programme doit afficher le résultat de l'opération demandée, suivi d'un
retour à la ligne. Si le nombre de paramètres n'est pas 3, le programme
affiche simplement un retour à la ligne.

Tu peux supposer que les chaînes ne contiennent ni erreur ni caractère
superflu. Les nombres négatifs, en entrée ou en sortie, auront un et un seul
'-' initial. Le résultat de l'opération tient dans un int.

Exemples :

$> ./do_op "123" "*" 456 | cat -e
56088$
$> ./do_op "9828" "/" 234 | cat -e
42$
$> ./do_op "1" "+" "-43" | cat -e
-42$
$> ./do_op | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : do_op
Expected files   : *.c, *.h
Allowed functions: atoi, printf, write
--------------------------------------------------------------------------------

Write a program that takes three strings:
- The first and the third one are representations of base-10 signed integers
  that fit in an int.
- The second one is an arithmetic operator chosen from: + - * / %

The program must display the result of the requested arithmetic operation,
followed by a newline. If the number of parameters is not 3, the program
just displays a newline.

You can assume the string have no mistakes or extraneous characters. Negative
numbers, in input or output, will have one and only one leading '-'. The
result of the operation fits in an int.

Examples:

$> ./do_op "123" "*" 456 | cat -e
56088$
$> ./do_op "9828" "/" 234 | cat -e
42$
$> ./do_op "1" "+" "-43" | cat -e
-42$
$> ./do_op | cat -e
$
```

</details>

## Exemples

```console
$> ./do_op "123" "*" 456
56088$
```

```console
$> ./do_op "9828" "/" 234
42$
```

```console
$> ./do_op "1" "+" "-43"
-42$
```

```console
$> ./do_op
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
