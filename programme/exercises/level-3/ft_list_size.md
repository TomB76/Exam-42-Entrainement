# ft_list_size

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `ft_list_size.c`
- **Contraintes** : Fonctions autorisées : aucune

## Prototype

```c
int ft_list_size(t_list *begin_list);
```

## Sujet (français)

```text
Nom du sujet      : ft_list_size
Fichiers attendus : ft_list_size.c, ft_list.h
Fonctions autorisées : aucune
--------------------------------------------------------------------------------

Écris une fonction qui renvoie le nombre d'éléments de la liste chaînée qui lui
est passée.

Elle doit être déclarée ainsi :

int	ft_list_size(t_list *begin_list);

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
Assignment name  : ft_list_size
Expected files   : ft_list_size.c, ft_list.h
Allowed functions:
--------------------------------------------------------------------------------

Write a function that returns the number of elements in the linked list that's
passed to it.

It must be declared as follows:

int	ft_list_size(t_list *begin_list);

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
