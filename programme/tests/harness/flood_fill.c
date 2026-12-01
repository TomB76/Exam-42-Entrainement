#include <stdio.h>
#include <stdlib.h>
#include "flood_fill.h"

void	flood_fill(char **tab, t_point size, t_point begin);

static char	**make_area(char **zone, t_point size)
{
	char	**area;
	int		x;
	int		y;

	area = malloc(sizeof(char *) * size.y);
	if (!area)
		return (NULL);
	y = 0;
	while (y < size.y)
	{
		area[y] = malloc(size.x + 1);
		x = 0;
		while (x < size.x)
		{
			area[y][x] = zone[y][x];
			x++;
		}
		area[y][x] = '\0';
		y++;
	}
	return (area);
}

static void	free_area(char **area, int height)
{
	int	y;

	y = 0;
	while (y < height)
	{
		free(area[y]);
		y++;
	}
	free(area);
}

static void	test(char **zone, t_point size, t_point begin)
{
	char	**area;
	int		y;

	area = make_area(zone, size);
	if (!area)
		return ;
	flood_fill(area, size, begin);
	printf("---\n");
	y = 0;
	while (y < size.y)
	{
		printf("%s\n", area[y]);
		y++;
	}
	free_area(area, size.y);
}

int	main(void)
{
	char	*z1[] = {"11111111", "10001001", "10010001", "10110001", "11100001"};
	char	*z2[] = {"AAA", "ABA", "AAA"};
	char	*z3[] = {"AB", "BA"};
	char	*z4[] = {"X"};
	char	*z5[] = {"AAAA", "AAAA", "AAAA", "AAAA"};

	test(z1, (t_point){8, 5}, (t_point){7, 4});
	test(z1, (t_point){8, 5}, (t_point){1, 1});
	test(z2, (t_point){3, 3}, (t_point){1, 1});
	test(z3, (t_point){2, 2}, (t_point){0, 0});
	test(z4, (t_point){1, 1}, (t_point){0, 0});
	test(z5, (t_point){4, 4}, (t_point){0, 0});
	return (0);
}
