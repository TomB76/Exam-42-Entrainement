#include <unistd.h>

void	ft_putstr(char *str)
{
	int	i;

	i = 0;
	while (str[i])
	{
		(void)write(1, &str[i], 1);
		i++;
	}
}
