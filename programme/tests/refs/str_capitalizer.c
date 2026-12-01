#include <unistd.h>

static int	is_letter(char c)
{
	return ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z'));
}

static char	to_lower(char c)
{
	if (c >= 'A' && c <= 'Z')
		return (c + 32);
	return (c);
}

static char	to_upper(char c)
{
	if (c >= 'a' && c <= 'z')
		return (c - 32);
	return (c);
}

int	main(int argc, char **argv)
{
	int		a;
	int		i;
	char	c;

	if (argc == 1)
		(void)write(1, "\n", 1);
	a = 1;
	while (a < argc)
	{
		i = 0;
		while (argv[a][i])
		{
			c = argv[a][i];
			if (is_letter(c))
			{
				if (i == 0 || argv[a][i - 1] == ' '
					|| argv[a][i - 1] == '\t')
					c = to_upper(c);
				else
					c = to_lower(c);
			}
			(void)write(1, &c, 1);
			i++;
		}
		(void)write(1, "\n", 1);
		a++;
	}
	return (0);
}
