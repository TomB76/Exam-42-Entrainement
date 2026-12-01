#include <stdio.h>
#include <stdlib.h>

int	*ft_rrange(int start, int end);

static void	test(int start, int end)
{
	int	*tab;
	int	size;
	int	i;

	tab = ft_rrange(start, end);
	if (!tab)
	{
		printf("NULL\n");
		return ;
	}
	if (end >= start)
		size = end - start + 1;
	else
		size = start - end + 1;
	printf("%d", size);
	i = 0;
	while (i < size)
	{
		printf(" %d", tab[i]);
		i++;
	}
	printf("\n");
	free(tab);
}

int	main(void)
{
	test(1, 3);
	test(-1, 2);
	test(0, 0);
	test(0, -3);
	test(5, 1);
	test(-3, -7);
	test(42, 42);
	return (0);
}
