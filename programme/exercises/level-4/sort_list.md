# sort_list

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `sort_list.c`
- **Contraintes** : Fonctions autorisées : aucune

## Prototype

```c
t_list *sort_list(t_list *lst, int (*cmp)(int, int));
```

## Sujet (français)

```text
Nom du sujet      : sort_list
Fichiers attendus : sort_list.c
Fonctions autorisées : aucune
--------------------------------------------------------------------------------

Écris la fonction suivante :

t_list	*sort_list(t_list* lst, int (*cmp)(int, int));

Cette fonction doit trier la liste passée en paramètre, en utilisant le pointeur
de fonction cmp pour choisir l'ordre à appliquer, et renvoie un pointeur vers le
premier élément de la liste triée.

Les doublons doivent être conservés.

Les entrées seront toujours cohérentes.

Tu dois utiliser le type t_list décrit dans le fichier list.h qui t'est fourni.
Tu dois inclure ce fichier (#include "list.h"), mais tu ne dois pas le rendre.
Nous utiliserons le nôtre pour compiler ton rendu.

Les fonctions passées comme cmp renverront toujours une valeur différente de 0
si a et b sont dans le bon ordre, 0 sinon.

Par exemple, la fonction suivante utilisée comme cmp triera la liste par ordre
croissant :

int ascending(int a, int b)
{
	return (a <= b);
}
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : sort_list
Expected files   : sort_list.c
Allowed functions:
--------------------------------------------------------------------------------

Write the following functions:

t_list	*sort_list(t_list* lst, int (*cmp)(int, int));

This function must sort the list given as a parameter, using the function
pointer cmp to select the order to apply, and returns a pointer to the
first element of the sorted list.

Duplications must remain.

Inputs will always be consistent.

You must use the type t_list described in the file list.h
that is provided to you. You must include that file
(#include "list.h"), but you must not turn it in. We will use our own
to compile your assignment.

Functions passed as cmp will always return a value different from
0 if a and b are in the right order, 0 otherwise.

For example, the following function used as cmp will sort the list
in ascending order:

int ascending(int a, int b)
{
	return (a <= b);
}
```

</details>

---

[← Retour à la liste](../../EXERCICES.md)
