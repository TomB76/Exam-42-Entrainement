#include <stdio.h>

char	*ft_strpbrk(const char *s1, const char *s2);

static void	test(const char *s1, const char *s2)
{
	char	*r;

	r = ft_strpbrk(s1, s2);
	if (r)
		printf("[%s]\n", r);
	else
		printf("NULL\n");
}

int	main(void)
{
	test("hello world", " ");
	test("hello", "lo");
	test("hello", "xyz");
	test("hello", "");
	test("", "abc");
	test("abc", "c");
	test("a,b;c", ";,");
	return (0);
}
