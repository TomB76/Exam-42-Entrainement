#include <unistd.h>

int	main(int argc, char **argv)
{
	int				i;
	int				a;
	unsigned char	seen[256] = {0};

	if (argc == 3)
	{
		a = 1;
		while (a <= 2)
		{
			i = 0;
			while (argv[a][i])
			{
				if (!seen[(unsigned char)argv[a][i]])
				{
					seen[(unsigned char)argv[a][i]] = 1;
					(void)write(1, &argv[a][i], 1);
				}
				i++;
			}
			a++;
		}
	}
	(void)write(1, "\n", 1);
	return (0);
}
