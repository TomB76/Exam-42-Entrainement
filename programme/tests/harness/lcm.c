#include <stdio.h>

unsigned int	lcm(unsigned int a, unsigned int b);

static void	test(unsigned int a, unsigned int b)
{
	printf("%u\n", lcm(a, b));
}

int	main(void)
{
	test(1, 1);
	test(4, 6);
	test(0, 5);
	test(5, 0);
	test(0, 0);
	test(21, 6);
	test(17, 3);
	test(42, 10);
	test(2, 3);
	test(100, 75);
	return (0);
}
