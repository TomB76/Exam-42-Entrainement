#include <unistd.h>

int	main(int argc, char **argv)
{
	int	len;
	int	end;
	int	start;
	int	i;

	if (argc == 2)
	{
		len = 0;
		while (argv[1][len])
			len++;
		end = len - 1;
		while (end >= 0 && (argv[1][end] == ' ' || argv[1][end] == '\t'))
			end--;
		start = end;
		while (start >= 0 && argv[1][start] != ' ' && argv[1][start] != '\t')
			start--;
		i = start + 1;
		while (i <= end)
		{
			(void)write(1, &argv[1][i], 1);
			i++;
		}
	}
	(void)write(1, "\n", 1);
	return (0);
}
