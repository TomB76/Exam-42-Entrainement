#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	int		i;
	int		first_start;
	int		first_end;
	int		wrote;

	if (argc >= 2)
	{
		s = argv[1];
		i = 0;
		while (s[i] == ' ' || s[i] == '\t')
			i++;
		first_start = i;
		while (s[i] && s[i] != ' ' && s[i] != '\t')
			i++;
		first_end = i - 1;
		wrote = 0;
		while (s[i])
		{
			while (s[i] == ' ' || s[i] == '\t')
				i++;
			if (!s[i])
				break ;
			if (wrote)
				(void)write(1, " ", 1);
			wrote = 1;
			while (s[i] && s[i] != ' ' && s[i] != '\t')
			{
				(void)write(1, &s[i], 1);
				i++;
			}
		}
		if (first_end >= first_start)
		{
			if (wrote)
				(void)write(1, " ", 1);
			while (first_start <= first_end)
			{
				(void)write(1, &s[first_start], 1);
				first_start++;
			}
		}
	}
	(void)write(1, "\n", 1);
	return (0);
}
