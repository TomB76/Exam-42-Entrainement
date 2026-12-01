# flood_fill

- **Rank** : 02
- **Niveau** : 4
- **Difficulté** : hard
- **Langage** : C
- **Fichier attendu** : `flood_fill.c`
- **Contraintes** : Fonctions autorisées : -

## Prototype

```c
void flood_fill(char **tab, t_point size, t_point begin);
```

## Sujet (français)

```text
Nom du sujet      : flood_fill
Fichiers attendus : *.c, *.h
Fonctions autorisées : aucune
--------------------------------------------------------------------------------

Écris une fonction qui prend un char ** comme tableau 2D de char, un t_point
comme dimensions de ce tableau et un t_point comme point de départ.

À partir du t_point 'begin' donné, cette fonction remplit toute une zone en
remplaçant les caractères à l'intérieur par le caractère 'F'. Une zone est un
groupe du même caractère délimité horizontalement et verticalement par d'autres
caractères ou par les bords du tableau.

La fonction flood_fill ne remplit pas en diagonale.

La fonction flood_fill sera prototypée ainsi :
  void  flood_fill(char **tab, t_point size, t_point begin);

La structure t_point est prototypée ainsi :

  typedef struct  s_point
  {
    int           x;
    int           y;
  }               t_point;

Exemple :

$> cat test.c
#include <stdlib.h>
#include <stdio.h>
#include "flood_fill.h"

char** make_area(char** zone, t_point size)
{
	char** new;

	new = malloc(sizeof(char*) * size.y);
	for (int i = 0; i < size.y; ++i)
	{
		new[i] = malloc(size.x + 1);
		for (int j = 0; j < size.x; ++j)
			new[i][j] = zone[i][j];
		new[i][size.x] = '\0';
	}

	return new;
}

int main(void)
{
	t_point size = {8, 5};
	char *zone[] = {
		"11111111",
		"10001001",
		"10010001",
		"10110001",
		"11100001",
	};

	char**  area = make_area(zone, size);
	for (int i = 0; i < size.y; ++i)
		printf("%s\n", area[i]);
	printf("\n");

	t_point begin = {7, 4};
	flood_fill(area, size, begin);
	for (int i = 0; i < size.y; ++i)
		printf("%s\n", area[i]);
	return (0);
}

$> gcc flood_fill.c test.c -o test; ./test
11111111
10001001
10010001
10110001
11100001

FFFFFFFF
F000F00F
F00F000F
F0FF000F
FFF0000F
$>
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : flood_fill
Expected files   : *.c, *.h
Allowed functions: -
--------------------------------------------------------------------------------

Write a function that takes a char ** as a 2-dimensional array of char, a
t_point as the dimensions of this array and a t_point as the starting point.

Starting from the given 'begin' t_point, this function fills an entire zone
by replacing characters inside with the character 'F'. A zone is an group of
the same character delimitated horizontally and vertically by other characters
or the array boundry.

The flood_fill function won't fill diagonally.

The flood_fill function will be prototyped like this:
  void  flood_fill(char **tab, t_point size, t_point begin);

The t_point structure is prototyped like this:

  typedef struct  s_point
  {
    int           x;
    int           y;
  }               t_point;

Example:

$> cat test.c
#include <stdlib.h>
#include <stdio.h>
#include "flood_fill.h"

char** make_area(char** zone, t_point size)
{
	char** new;

	new = malloc(sizeof(char*) * size.y);
	for (int i = 0; i < size.y; ++i)
	{
		new[i] = malloc(size.x + 1);
		for (int j = 0; j < size.x; ++j)
			new[i][j] = zone[i][j];
		new[i][size.x] = '\0';
	}

	return new;
}

int main(void)
{
	t_point size = {8, 5};
	char *zone[] = {
		"11111111",
		"10001001",
		"10010001",
		"10110001",
		"11100001",
	};

	char**  area = make_area(zone, size);
	for (int i = 0; i < size.y; ++i)
		printf("%s\n", area[i]);
	printf("\n");

	t_point begin = {7, 4};
	flood_fill(area, size, begin);
	for (int i = 0; i < size.y; ++i)
		printf("%s\n", area[i]);
	return (0);
}

$> gcc flood_fill.c test.c -o test; ./test
11111111
10001001
10010001
10110001
11100001

FFFFFFFF
F000F00F
F00F000F
F0FF000F
FFF0000F
$>
```

</details>

## Exemples

```console
$> cat test.c
#include <stdlib.h>
#include <stdio.h>
#include "flood_fill.h"
```

```console
$> gcc flood_fill.c test.c -o test; ./test
11111111
10001001
10010001
10110001
11100001
```

---

[← Retour à la liste](../../EXERCICES.md)
