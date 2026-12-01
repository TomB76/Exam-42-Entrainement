#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;
	int	j;
	int	ok;

	if (argc == 3)
	{
		i = 0;
		j = 0;
		ok = 1;
		while (argv[1][i])
		{
			while (argv[2][j] && argv[2][j] != argv[1][i])
				j++;
			if (!argv[2][j])
			{
				ok = 0;
				break ;
			}
			j++;
			i++;
		}
		if (ok)
			(void)write(1, "1", 1);
		else
			(void)write(1, "0", 1);
	}
	(void)write(1, "\n", 1);
	return (0);
}
