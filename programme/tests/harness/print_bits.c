#include <stdio.h>

void	print_bits(unsigned char octet);

int	main(void)
{
	unsigned char	vals[] = {0, 1, 2, 4, 38, 128, 255};
	int				i;

	i = 0;
	while (i < 7)
	{
		printf("[");
		fflush(stdout);
		print_bits(vals[i]);
		printf("]\n");
		i++;
	}
	return (0);
}
