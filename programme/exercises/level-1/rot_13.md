# rot_13

- **Rank** : 02
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : C
- **Fichier attendu** : `rot_13.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : rot_13
Fichiers attendus : rot_13.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et l'affiche en remplaçant chacune de
ses lettres par la lettre située 13 places plus loin dans l'ordre alphabétique.

'z' devient 'm' et 'Z' devient 'M'. La casse n'est pas modifiée.

La sortie sera suivie d'un retour à la ligne.

Si le nombre d'arguments n'est pas 1, le programme affiche un retour à la
ligne.

Exemple :

$>./rot_13 "abc"
nop
$>./rot_13 "My horse is Amazing." | cat -e
Zl ubefr vf Nznmvat.$
$>./rot_13 "AkjhZ zLKIJz , 23y " | cat -e
NxwuM mYXVWm , 23l $
$>./rot_13 | cat -e
$
$>
$>./rot_13 "" | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : rot_13
Expected files   : rot_13.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it, replacing each of its
letters by the letter 13 spaces ahead in alphabetical order.

'z' becomes 'm' and 'Z' becomes 'M'. Case remains unaffected.

The output will be followed by a newline.

If the number of arguments is not 1, the program displays a newline.

Example:

$>./rot_13 "abc"
nop
$>./rot_13 "My horse is Amazing." | cat -e
Zl ubefr vf Nznmvat.$
$>./rot_13 "AkjhZ zLKIJz , 23y " | cat -e
NxwuM mYXVWm , 23l $
$>./rot_13 | cat -e
$
$>
$>./rot_13 "" | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./rot_13 "abc"
nop
```

```console
$> ./rot_13 "My horse is Amazing."
Zl ubefr vf Nznmvat.$
```

```console
$> ./rot_13 "AkjhZ zLKIJz , 23y "
NxwuM mYXVWm , 23l $
```

```console
$> ./rot_13
(nouvelle ligne seulement)
```

```console
$> ./rot_13 ""
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
