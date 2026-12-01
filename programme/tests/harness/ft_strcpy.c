#include <stdio.h>

char	*ft_strcpy(char *s1, char *s2);

static void	test(char *src)
{
	char	dst[256];
	int		i;
	char	*ret;

	i = 0;
	while (i < 256)
	{
		dst[i] = 'X';
		i++;
	}
	ret = ft_strcpy(dst, src);
	printf("src=[%s] dst=[%s] return_ok=%d\n", src, dst, ret == dst);
}

int	main(void)
{
	test("Hello");
	test("");
	test("a");
	test("a longer string with spaces and tabs\tend");
	return (0);
}
