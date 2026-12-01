# repeat_alpha

- **Rank** : 02
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : C
- **Fichier attendu** : `repeat_alpha.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : repeat_alpha
Fichiers attendus : repeat_alpha.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme appelé repeat_alpha qui prend une chaîne et l'affiche en
répétant chaque caractère alphabétique autant de fois que son index
alphabétique, suivi d'un retour à la ligne.

'a' devient 'a', 'b' devient 'bb', 'e' devient 'eeeee', etc...

La casse reste inchangée.

Si le nombre d'arguments n'est pas 1, affiche simplement un retour à la ligne.

Exemples :

$>./repeat_alpha "abc"
abbccc
$>./repeat_alpha "Alex." | cat -e
Alllllllllllleeeeexxxxxxxxxxxxxxxxxxxxxxxx.$
$>./repeat_alpha 'abacadaba 42!' | cat -e
abbacccaddddabba 42!$
$>./repeat_alpha | cat -e
$
$>
$>./repeat_alpha "" | cat -e
$
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : repeat_alpha
Expected files   : repeat_alpha.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program called repeat_alpha that takes a string and display it
repeating each alphabetical character as many times as its alphabetical index,
followed by a newline.

'a' becomes 'a', 'b' becomes 'bb', 'e' becomes 'eeeee', etc...

Case remains unchanged.

If the number of arguments is not 1, just display a newline.

Examples:

$>./repeat_alpha "abc"
abbccc
$>./repeat_alpha "Alex." | cat -e
Alllllllllllleeeeexxxxxxxxxxxxxxxxxxxxxxxx.$
$>./repeat_alpha 'abacadaba 42!' | cat -e
abbacccaddddabba 42!$
$>./repeat_alpha | cat -e
$
$>
$>./repeat_alpha "" | cat -e
$
$>
```

</details>

## Exemples

```console
$> ./repeat_alpha "abc"
abbccc
```

```console
$> ./repeat_alpha "Alex."
Alllllllllllleeeeexxxxxxxxxxxxxxxxxxxxxxxx.$
```

```console
$> ./repeat_alpha 'abacadaba 42!'
abbacccaddddabba 42!$
```

```console
$> ./repeat_alpha
(nouvelle ligne seulement)
```

```console
$> ./repeat_alpha ""
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
