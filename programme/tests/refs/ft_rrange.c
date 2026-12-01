#include <stdlib.h>

int	*ft_rrange(int start, int end)
{
	int	*tab;
	int	size;
	int	i;

	if (end >= start)
		size = end - start + 1;
	else
		size = start - end + 1;
	tab = malloc(sizeof(int) * size);
	if (!tab)
		return (NULL);
	i = 0;
	while (i < size)
	{
		if (end >= start)
			tab[i] = end - i;
		else
			tab[i] = end + i;
		i++;
	}
	return (tab);
}
