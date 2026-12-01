#include <stdio.h>

int	max(int *tab, unsigned int len);

int	main(void)
{
	int	a1[] = {1, 2, 3};
	int	a2[] = {-5, -2, -10};
	int	a3[] = {42};
	int	a4[] = {5, 5, 5};
	int	a5[] = {-1, -2, -3};

	printf("%d\n", max(a1, 3));
	printf("%d\n", max(a2, 3));
	printf("%d\n", max(a3, 1));
	printf("%d\n", max(a4, 3));
	printf("%d\n", max(a5, 3));
	printf("%d\n", max(a1, 0));
	printf("%d\n", max(0, 0));
	return (0);
}
