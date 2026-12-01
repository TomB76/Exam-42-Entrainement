#include <unistd.h>

static int	ft_atoi(char *str)
{
	int	n;

	n = 0;
	while (*str >= '0' && *str <= '9')
	{
		n = n * 10 + (*str - '0');
		str++;
	}
	return (n);
}

static void	put_hex(unsigned int n)
{
	char	c;

	if (n >= 16)
		put_hex(n / 16);
	c = "0123456789abcdef"[n % 16];
	(void)write(1, &c, 1);
}

int	main(int argc, char **argv)
{
	if (argc == 2)
		put_hex((unsigned int)ft_atoi(argv[1]));
	(void)write(1, "\n", 1);
	return (0);
}
