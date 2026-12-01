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

static void	put_nbr(int n)
{
	char	c;

	if (n >= 10)
		put_nbr(n / 10);
	c = '0' + (n % 10);
	(void)write(1, &c, 1);
}

int	main(int argc, char **argv)
{
	int	n;
	int	i;

	if (argc >= 2)
	{
		n = ft_atoi(argv[1]);
		i = 1;
		while (i <= 9)
		{
			put_nbr(i);
			(void)write(1, " x ", 3);
			put_nbr(n);
			(void)write(1, " = ", 3);
			put_nbr(i * n);
			(void)write(1, "\n", 1);
			i++;
		}
	}
	else
		(void)write(1, "\n", 1);
	return (0);
}
