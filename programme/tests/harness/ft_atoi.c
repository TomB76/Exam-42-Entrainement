#include <stdio.h>

int	ft_atoi(const char *str);

int	main(void)
{
	const char	*tests[] = {
		"42", "   -123abc", "+7", "0", "2147483647", "-2147483648",
		"", "abc", "  \t\n 42", "-0", "00042"
	};
	int			i;

	i = 0;
	while (i < 11)
	{
		printf("%d\n", ft_atoi(tests[i]));
		i++;
	}
	return (0);
}
