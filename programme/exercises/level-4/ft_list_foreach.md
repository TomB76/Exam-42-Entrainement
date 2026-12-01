# ft_list_foreach

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `ft_list_foreach.c`
- **Contraintes** : Fonctions autorisées : aucune

## Prototype

```c
void ft_list_foreach(t_list *begin_list, void (*f)(void *));
```

## Sujet (français)

```text
Nom du sujet      : ft_list_foreach
Fichiers attendus : ft_list_foreach.c, ft_list.h
Fonctions autorisées : aucune
--------------------------------------------------------------------------------

Écris une fonction qui prend une liste et un pointeur de fonction, et applique
cette fonction à chaque élément de la liste.

Elle doit être déclarée ainsi :

void    ft_list_foreach(t_list *begin_list, void (*f)(void *));

La fonction pointée par f sera utilisée ainsi :

(*f)(list_ptr->data);

Tu dois utiliser la structure suivante, et la rendre dans un fichier appelé
ft_list.h :

typedef struct    s_list
{
    struct s_list *next;
    void          *data;
}                 t_list;
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : ft_list_foreach
Expected files   : ft_list_foreach.c, ft_list.h
Allowed functions:
--------------------------------------------------------------------------------

Write a function that takes a list and a function pointer, and applies this
function to each element of the list.

It must be declared as follows:

void    ft_list_foreach(t_list *begin_list, void (*f)(void *));

The function pointed to by f will be used as follows:

(*f)(list_ptr->data);

You must use the following structure, and turn it in as a file called
ft_list.h:

typedef struct    s_list
{
    struct s_list *next;
    void          *data;
}                 t_list;
```

</details>

---

[← Retour à la liste](../../EXERCICES.md)
