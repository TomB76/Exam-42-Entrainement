#include <stdio.h>

size_t	ft_strcspn(const char *s, const char *reject);

int	main(void)
{
	printf("%zu\n", ft_strcspn("hello world", " "));
	printf("%zu\n", ft_strcspn("abcdef", "x"));
	printf("%zu\n", ft_strcspn("abcdef", "fed"));
	printf("%zu\n", ft_strcspn("", "abc"));
	printf("%zu\n", ft_strcspn("abc", ""));
	printf("%zu\n", ft_strcspn("hello", "lo"));
	printf("%zu\n", ft_strcspn("42abc", "0123456789"));
	printf("%zu\n", ft_strcspn("abcabc", "c"));
	return (0);
}
