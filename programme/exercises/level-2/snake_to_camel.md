# snake_to_camel

- **Rank** : 02
- **Niveau** : 2
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `snake_to_camel.c`
- **Contraintes** : Fonctions autorisées : malloc, free, realloc, write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : snake_to_camel
Fichiers attendus : snake_to_camel.c
Fonctions autorisées : malloc, free, realloc, write
--------------------------------------------------------------------------------

Écris un programme qui prend une seule chaîne au format snake_case et la
convertit en une chaîne au format lowerCamelCase.

Une chaîne snake_case est une chaîne où chaque mot est en minuscules, séparé
par un underscore "_".

Une chaîne lowerCamelCase est une chaîne où chaque mot commence par une lettre
majuscule, sauf le premier.

Exemples :
$>./snake_to_camel "here_is_a_snake_case_word"
hereIsASnakeCaseWord
$>./snake_to_camel "hello_world" | cat -e
helloWorld$
$>./snake_to_camel | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : snake_to_camel
Expected files   : snake_to_camel.c
Allowed functions: malloc, free, realloc, write
--------------------------------------------------------------------------------

Write a program that takes a single string in snake_case format
and converts it into a string in lowerCamelCase format.

A snake_case string is a string where each word is in lower case, separated by
an underscore "_".

A lowerCamelCase string is a string where each word begins with a capital letter
except for the first one.

Examples:
$>./snake_to_camel "here_is_a_snake_case_word"
hereIsASnakeCaseWord
$>./snake_to_camel "hello_world" | cat -e
helloWorld$
$>./snake_to_camel | cat -e
$
```

</details>

## Exemples

```console
$> ./snake_to_camel "here_is_a_snake_case_word"
hereIsASnakeCaseWord
```

```console
$> ./snake_to_camel "hello_world"
helloWorld$
```

```console
$> ./snake_to_camel
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
