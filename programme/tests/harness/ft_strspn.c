#include <stdio.h>

size_t	ft_strspn(const char *s, const char *accept);

int	main(void)
{
	printf("%zu\n", ft_strspn("hello", "hel"));
	printf("%zu\n", ft_strspn("hello", "xyz"));
	printf("%zu\n", ft_strspn("abc", ""));
	printf("%zu\n", ft_strspn("", "abc"));
	printf("%zu\n", ft_strspn("aaabbb", "a"));
	printf("%zu\n", ft_strspn("abcdef", "abcdef"));
	printf("%zu\n", ft_strspn("abc123", "abc"));
	return (0);
}
