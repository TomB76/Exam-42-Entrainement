#include <stdio.h>
#include <stdlib.h>

char	*ft_strdup(char *src);

int	main(void)
{
	char	*tests[] = {"Hello", "", "a b c", "a long duplicated string\twith tab"};
	char	*dup;
	int		i;

	i = 0;
	while (i < 4)
	{
		dup = ft_strdup(tests[i]);
		if (!dup)
			printf("NULL\n");
		else
		{
			printf("[%s]\n", dup);
			free(dup);
		}
		i++;
	}
	return (0);
}
