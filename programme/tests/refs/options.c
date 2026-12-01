#include <unistd.h>

static void	usage(void)
{
	(void)write(1, "options: abcdefghijklmnopqrstuvwxyz\n", 36);
}

static void	invalid(void)
{
	(void)write(1, "Invalid Option\n", 15);
}

int	main(int argc, char **argv)
{
	unsigned int	opts;
	int				i;
	int				j;
	int				byte;
	int				bit;
	char			c;

	if (argc == 1)
	{
		usage();
		return (0);
	}
	opts = 0;
	i = 1;
	while (i < argc)
	{
		if (argv[i][0] != '-' || argv[i][1] == '\0')
		{
			invalid();
			return (0);
		}
		j = 1;
		while (argv[i][j])
		{
			c = argv[i][j];
			if (c == 'h')
			{
				usage();
				return (0);
			}
			if (c < 'a' || c > 'z')
			{
				invalid();
				return (0);
			}
			opts |= 1u << (c - 'a');
			j++;
		}
		i++;
	}
	byte = 3;
	while (byte >= 0)
	{
		bit = 7;
		while (bit >= 0)
		{
			c = '0' + ((opts >> (byte * 8 + bit)) & 1);
			(void)write(1, &c, 1);
			bit--;
		}
		if (byte > 0)
			(void)write(1, " ", 1);
		byte--;
	}
	(void)write(1, "\n", 1);
	return (0);
}
