#include <stdio.h>

void	ft_swap(int *a, int *b);

int	main(void)
{
	int	a;
	int	b;

	a = 42;
	b = -7;
	ft_swap(&a, &b);
	printf("%d %d\n", a, b);
	a = 0;
	b = 0;
	ft_swap(&a, &b);
	printf("%d %d\n", a, b);
	a = 2147483647;
	b = -2147483648;
	ft_swap(&a, &b);
	printf("%d %d\n", a, b);
	return (0);
}
