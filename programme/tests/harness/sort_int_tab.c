#include <stdio.h>

void	sort_int_tab(int *tab, unsigned int size);

static void	test(int *tab, unsigned int size)
{
	unsigned int	i;

	sort_int_tab(tab, size);
	printf("[");
	i = 0;
	while (i < size)
	{
		if (i)
			printf(" ");
		printf("%d", tab[i]);
		i++;
	}
	printf("]\n");
}

int	main(void)
{
	int	a[] = {3, 1, 2};
	int	b[] = {5, 5, 1, -1, 0};
	int	c[] = {42};
	int	d[] = {1, 2, 3};
	int	e[] = {9, 8, 7, 6, 5, 4, 3, 2, 1};
	int	*empty;

	empty = NULL;
	test(empty, 0);
	test(a, 3);
	test(b, 5);
	test(c, 1);
	test(d, 3);
	test(e, 9);
	return (0);
}
