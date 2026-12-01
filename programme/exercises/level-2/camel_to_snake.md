# camel_to_snake

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `camel_to_snake.c`
- **Contraintes** : Fonctions autorisées : malloc, realloc, write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : camel_to_snake
Fichiers attendus : camel_to_snake.c
Fonctions autorisées : malloc, realloc, write
--------------------------------------------------------------------------------

Écris un programme qui prend une seule chaîne au format lowerCamelCase et la
convertit en une chaîne au format snake_case.

Une chaîne lowerCamelCase est une chaîne où chaque mot commence par une lettre
majuscule, sauf le premier.

Une chaîne snake_case est une chaîne où chaque mot est en minuscules, séparé
par un underscore "_".

Exemples :
$>./camel_to_snake "hereIsACamelCaseWord"
here_is_a_camel_case_word
$>./camel_to_snake "helloWorld" | cat -e
hello_world$
$>./camel_to_snake | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : camel_to_snake
Expected files   : camel_to_snake.c
Allowed functions: malloc, realloc, write
--------------------------------------------------------------------------------

Write a program that takes a single string in lowerCamelCase format
and converts it into a string in snake_case format.

A lowerCamelCase string is a string where each word begins with a capital letter
except for the first one.

A snake_case string is a string where each word is in lower case, separated by
an underscore "_".

Examples:
$>./camel_to_snake "hereIsACamelCaseWord"
here_is_a_camel_case_word
$>./camel_to_snake "helloWorld" | cat -e
hello_world$
$>./camel_to_snake | cat -e
$
```

</details>

## Exemples

```console
$> ./camel_to_snake "hereIsACamelCaseWord"
here_is_a_camel_case_word
```

```console
$> ./camel_to_snake "helloWorld"
hello_world$
```

```console
$> ./camel_to_snake
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
