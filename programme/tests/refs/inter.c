#include <unistd.h>

static int	contains(char *s, char c)
{
	int	i;

	i = 0;
	while (s[i])
	{
		if (s[i] == c)
			return (1);
		i++;
	}
	return (0);
}

int	main(int argc, char **argv)
{
	int				i;
	unsigned char	seen[256] = {0};

	if (argc == 3)
	{
		i = 0;
		while (argv[1][i])
		{
			if (!seen[(unsigned char)argv[1][i]])
			{
				seen[(unsigned char)argv[1][i]] = 1;
				if (contains(argv[2], argv[1][i]))
					(void)write(1, &argv[1][i], 1);
			}
			i++;
		}
	}
	(void)write(1, "\n", 1);
	return (0);
}
