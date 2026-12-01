#include <stdio.h>

int	ft_strcmp(char *s1, char *s2);

static void	test(char *s1, char *s2)
{
	int	r;

	r = ft_strcmp(s1, s2);
	if (r < 0)
		r = -1;
	else if (r > 0)
		r = 1;
	printf("%d\n", r);
}

int	main(void)
{
	test("abc", "abc");
	test("abc", "abd");
	test("abd", "abc");
	test("abc", "ab");
	test("ab", "abc");
	test("", "");
	test("", "a");
	test("a", "");
	test("Hello", "Hello world");
	return (0);
}
