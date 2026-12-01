#include <stdio.h>
#include <stdlib.h>

int	main(int argc, char **argv)
{
	long	n;
	long	div;
	int		first;

	if (argc != 2)
	{
		printf("\n");
		return (0);
	}
	n = atoi(argv[1]);
	if (n == 1 || n == 0)
	{
		printf("%ld\n", n);
		return (0);
	}
	if (n < 0)
	{
		printf("\n");
		return (0);
	}
	first = 1;
	div = 2;
	while (n > 1 && div <= n)
	{
		if (n % div == 0)
		{
			if (!first)
				printf("*");
			printf("%ld", div);
			first = 0;
			n /= div;
		}
		else
			div++;
	}
	printf("\n");
	return (0);
}
