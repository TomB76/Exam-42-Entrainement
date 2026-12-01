#include <stdio.h>
#include <stdlib.h>
#include "ft_list.h"

void	ft_list_foreach(t_list *begin_list, void (*f)(void *));

static void	add_one(void *p)
{
	(*(int *)p)++;
}

static void	print_string(void *p)
{
	printf("<%s>", (char *)p);
}

static t_list	*node(void *data)
{
	t_list	*new;

	new = malloc(sizeof(t_list));
	new->data = data;
	new->next = NULL;
	return (new);
}

int	main(void)
{
	int		vals[4] = {0, 1, 2, 3};
	t_list	*nodes[4];
	t_list	*s1;
	t_list	*s2;
	t_list	*s3;
	int		i;

	i = 3;
	while (i >= 0)
	{
		nodes[i] = node(&vals[i]);
		nodes[i]->next = NULL;
		if (i < 3)
			nodes[i]->next = nodes[i + 1];
		i--;
	}
	ft_list_foreach(nodes[0], add_one);
	i = 0;
	while (i < 4)
	{
		printf("%d ", vals[i]);
		i++;
	}
	printf("\n");
	ft_list_foreach(NULL, add_one);
	printf("empty-ok\n");
	s1 = node("alpha");
	s2 = node("beta");
	s3 = node("gamma");
	s1->next = s2;
	s2->next = s3;
	ft_list_foreach(s1, print_string);
	printf("\n");
	free(s1);
	free(s2);
	free(s3);
	i = 0;
	while (i < 4)
	{
		free(nodes[i]);
		i++;
	}
	return (0);
}
