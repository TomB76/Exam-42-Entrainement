#include <stdio.h>

int	is_power_of_2(unsigned int n);

int	main(void)
{
	unsigned int	vals[] = {0, 1, 2, 3, 4, 5, 8, 16, 1024, 4294967295u};
	int				i;

	i = 0;
	while (i < 10)
	{
		printf("%u:%d\n", vals[i], is_power_of_2(vals[i]));
		i++;
	}
	return (0);
}
