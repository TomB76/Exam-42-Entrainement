#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

char	*ft_itoa(int nbr);

static void	test(int n)
{
	char	*str;

	str = ft_itoa(n);
	if (!str)
		printf("NULL\n");
	else
	{
		printf("[%s]\n", str);
		free(str);
	}
}

int	main(void)
{
	test(INT_MIN);
	test(INT_MAX);
	test(0);
	test(42);
	test(-42);
	test(1);
	test(-1);
	test(1000);
	test(-1000);
	return (0);
}
