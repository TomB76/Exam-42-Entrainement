#include <stdio.h>
#include <stdlib.h>

int	main(int argc, char **argv)
{
	int			a;
	int			b;
	char		op;
	long long	res;

	if (argc != 4)
	{
		printf("\n");
		return (0);
	}
	a = atoi(argv[1]);
	b = atoi(argv[3]);
	op = argv[2][0];
	res = 0;
	if (op == '+')
		res = (long long)a + b;
	else if (op == '-')
		res = (long long)a - b;
	else if (op == '*')
		res = (long long)a * b;
	else if (op == '/' && b != 0)
		res = (long long)a / b;
	else if (op == '%' && b != 0)
		res = (long long)a % b;
	printf("%d\n", (int)res);
	return (0);
}
