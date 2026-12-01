# ft_rrange

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `ft_rrange.c`
- **Contraintes** : Fonctions autorisées : malloc

## Prototype

```c
int *ft_rrange(int start, int end);
```

## Sujet (français)

```text
Nom du sujet      : ft_rrange
Fichiers attendus : ft_rrange.c
Fonctions autorisées : malloc
--------------------------------------------------------------------------------

Écris la fonction suivante :

int     *ft_rrange(int start, int end);

Elle doit allouer (avec malloc()) un tableau d'entiers, le remplir avec des
valeurs consécutives qui commencent à end et se terminent à start (start et end
inclus !), puis renvoyer un pointeur vers la première valeur du tableau.

Exemples :

- Avec (1, 3), tu renverras un tableau contenant 3, 2 et 1
- Avec (-1, 2), tu renverras un tableau contenant 2, 1, 0 et -1.
- Avec (0, 0), tu renverras un tableau contenant 0.
- Avec (0, -3), tu renverras un tableau contenant -3, -2, -1 et 0.
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : ft_rrange
Expected files   : ft_rrange.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write the following function:

int     *ft_rrange(int start, int end);

It must allocate (with malloc()) an array of integers, fill it with consecutive
values that begin at end and end at start (Including start and end !), then
return a pointer to the first value of the array.

Examples:

- With (1, 3) you will return an array containing 3, 2 and 1
- With (-1, 2) you will return an array containing 2, 1, 0 and -1.
- With (0, 0) you will return an array containing 0.
- With (0, -3) you will return an array containing -3, -2, -1 and 0.
```

</details>

## Exemples

```console
$> With (1, 3) you will return an array containing 3, 2 and 1
```

```console
$> With (-1, 2) you will return an array containing 2, 1, 0 and -1.
```

```console
$> With (0, 0) you will return an array containing 0.
```

```console
$> With (0, -3) you will return an array containing -3, -2, -1 and 0.
```

---

[← Retour à la liste](../../EXERCICES.md)
