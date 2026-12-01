#include <stdio.h>

unsigned char	reverse_bits(unsigned char octet);

int	main(void)
{
	unsigned char	vals[] = {0, 1, 2, 38, 128, 255, 77};
	int				i;

	i = 0;
	while (i < 7)
	{
		printf("%u\n", (unsigned int)reverse_bits(vals[i]));
		i++;
	}
	return (0);
}
