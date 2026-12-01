#include <stdio.h>
#include <stdlib.h>

char	**ft_split(char *str);

static void	test(char *str)
{
	char	**tab;
	int		i;

	tab = ft_split(str);
	if (!tab)
	{
		printf("NULL\n");
		return ;
	}
	printf("[");
	i = 0;
	while (tab[i])
	{
		if (i)
			printf("|");
		printf("%s", tab[i]);
		i++;
	}
	printf("] count=%d\n", i);
	i = 0;
	while (tab[i])
	{
		free(tab[i]);
		i++;
	}
	free(tab);
}

int	main(void)
{
	test("hello world");
	test("  a  b\tc\nd ");
	test("");
	test("   ");
	test("one");
	test("a");
	test("\t\n");
	test("  hello   world  ");
	return (0);
}
