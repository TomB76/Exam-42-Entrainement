#include <unistd.h>

int	main(int argc, char **argv)
{
	int	len;
	int	i;
	int	end;
	int	start;
	int	first;

	if (argc == 2)
	{
		len = 0;
		while (argv[1][len])
			len++;
		i = len - 1;
		first = 1;
		while (i >= 0)
		{
			while (i >= 0 && (argv[1][i] == ' ' || argv[1][i] == '\t'))
				i--;
			if (i < 0)
				break ;
			end = i;
			while (i >= 0 && argv[1][i] != ' ' && argv[1][i] != '\t')
				i--;
			if (!first)
				(void)write(1, " ", 1);
			first = 0;
			start = i + 1;
			while (start <= end)
			{
				(void)write(1, &argv[1][start], 1);
				start++;
			}
		}
	}
	(void)write(1, "\n", 1);
	return (0);
}
