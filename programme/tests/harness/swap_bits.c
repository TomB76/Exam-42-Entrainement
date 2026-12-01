#include <stdio.h>

unsigned char	swap_bits(unsigned char octet);

int	main(void)
{
	unsigned char	vals[] = {0, 1, 16, 65, 255, 38};
	int				i;

	i = 0;
	while (i < 6)
	{
		printf("%u\n", (unsigned int)swap_bits(vals[i]));
		i++;
	}
	return (0);
}
