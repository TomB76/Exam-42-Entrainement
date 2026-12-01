# alpha_mirror

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `alpha_mirror.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : alpha_mirror
Fichiers attendus : alpha_mirror.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme appelé alpha_mirror qui prend une chaîne et affiche cette
chaîne après avoir remplacé chaque caractère alphabétique par le caractère
alphabétique opposé, suivi d'un retour à la ligne.

'a' devient 'z', 'Z' devient 'A'
'd' devient 'w', 'M' devient 'N'

et ainsi de suite.

La casse n'est pas modifiée.

Si le nombre d'arguments n'est pas 1, affiche uniquement un retour à la ligne.

Exemples :

$>./alpha_mirror "abc"
zyx
$>./alpha_mirror "My horse is Amazing." | cat -e
Nb slihv rh Znzarmt.$
$>./alpha_mirror | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : alpha_mirror
Expected files   : alpha_mirror.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program called alpha_mirror that takes a string and displays this string
after replacing each alphabetical character by the opposite alphabetical
character, followed by a newline.

'a' becomes 'z', 'Z' becomes 'A'
'd' becomes 'w', 'M' becomes 'N'

and so on.

Case is not changed.

If the number of arguments is not 1, display only a newline.

Examples:

$>./alpha_mirror "abc"
zyx
$>./alpha_mirror "My horse is Amazing." | cat -e
Nb slihv rh Znzarmt.$
$>./alpha_mirror | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./alpha_mirror "abc"
zyx
```

```console
$> ./alpha_mirror "My horse is Amazing."
Nb slihv rh Znzarmt.$
```

```console
$> ./alpha_mirror
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
