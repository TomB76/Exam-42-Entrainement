# ft_range

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `ft_range.c`
- **Contraintes** : Fonctions autorisées : malloc

## Prototype

```c
int *ft_range(int start, int end);
```

## Sujet (français)

```text
Nom du sujet      : ft_range
Fichiers attendus : ft_range.c
Fonctions autorisées : malloc
--------------------------------------------------------------------------------

Écris la fonction suivante :

int     *ft_range(int start, int end);

Elle doit allouer (avec malloc()) un tableau d'entiers, le remplir avec des
valeurs consécutives qui commencent à start et se terminent à end (start et end
inclus !), puis renvoyer un pointeur vers la première valeur du tableau.

Exemples :

- Avec (1, 3), tu renverras un tableau contenant 1, 2 et 3.
- Avec (-1, 2), tu renverras un tableau contenant -1, 0, 1 et 2.
- Avec (0, 0), tu renverras un tableau contenant 0.
- Avec (0, -3), tu renverras un tableau contenant 0, -1, -2 et -3.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : ft_range
Expected files   : ft_range.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write the following function:

int     *ft_range(int start, int end);

It must allocate (with malloc()) an array of integers, fill it with consecutive
values that begin at start and end at end (Including start and end !), then
return a pointer to the first value of the array.

Examples:

- With (1, 3) you will return an array containing 1, 2 and 3.
- With (-1, 2) you will return an array containing -1, 0, 1 and 2.
- With (0, 0) you will return an array containing 0.
- With (0, -3) you will return an array containing 0, -1, -2 and -3.
```

</details>

## Exemples

```console
$> With (1, 3) you will return an array containing 1, 2 and 3.
```

```console
$> With (-1, 2) you will return an array containing -1, 0, 1 and 2.
```

```console
$> With (0, 0) you will return an array containing 0.
```

```console
$> With (0, -3) you will return an array containing 0, -1, -2 and -3.
```

---

[← Retour à la liste](../../EXERCICES.md)
