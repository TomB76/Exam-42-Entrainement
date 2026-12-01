#include <stdio.h>
#include <string.h>

char	*ft_strrev(char *str);

static void	test(char *src)
{
	char	buf[128];
	char	*ret;

	strcpy(buf, src);
	ret = ft_strrev(buf);
	printf("[%s] return_ok=%d\n", buf, ret == buf);
}

int	main(void)
{
	test("");
	test("a");
	test("ab");
	test("abc");
	test("Hello, world!");
	test("12345");
	return (0);
}
