#include <unistd.h>

void	ft_putstr(char *str);

int	main(void)
{
	char	*tests[] = {"Hello, 42!", "", "a b\tc", "lorem ipsum dolor sit amet"};
	int		i;

	i = 0;
	while (i < 4)
	{
		(void)write(1, "[", 1);
		ft_putstr(tests[i]);
		(void)write(1, "]\n", 2);
		i++;
	}
	return (0);
}
