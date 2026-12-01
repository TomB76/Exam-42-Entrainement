#include <stdio.h>

int	ft_strlen(char *str);

int	main(void)
{
	char	big[1001];
	int		i;

	i = 0;
	while (i < 1000)
	{
		big[i] = 'x';
		i++;
	}
	big[1000] = '\0';
	printf("%d\n", ft_strlen(""));
	printf("%d\n", ft_strlen("a"));
	printf("%d\n", ft_strlen("Hello, world!"));
	printf("%d\n", ft_strlen(big));
	return (0);
}
