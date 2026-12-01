#include <stdio.h>

int	ft_atoi_base(const char *str, int str_base);

static void	test(const char *str, int base)
{
	printf("%d\n", ft_atoi_base(str, base));
}

int	main(void)
{
	test("101010", 2);
	test("-101010", 2);
	test("2a", 16);
	test("2A", 16);
	test("12fdb3", 16);
	test("12FDB3", 16);
	test("777", 8);
	test("123", 10);
	test("0", 8);
	test("", 10);
	test("-", 10);
	test("12G", 16);
	test("10102", 2);
	test("Ff", 16);
	return (0);
}
