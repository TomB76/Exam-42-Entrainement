#include <stdio.h>
#include <stdlib.h>
#include "ft_list.h"

int	ft_list_size(t_list *begin_list);

static t_list	*make_list(int *vals, int n)
{
	t_list	*head;
	t_list	*node;
	int		i;

	head = NULL;
	i = n - 1;
	while (i >= 0)
	{
		node = malloc(sizeof(t_list));
		node->data = &vals[i];
		node->next = head;
		head = node;
		i--;
	}
	return (head);
}

static void	free_list(t_list *list)
{
	t_list	*next;

	while (list)
	{
		next = list->next;
		free(list);
		list = next;
	}
}

int	main(void)
{
	int		vals[5] = {10, 20, 30, 40, 50};
	t_list	*list;

	printf("%d\n", ft_list_size(NULL));
	list = make_list(vals, 1);
	printf("%d\n", ft_list_size(list));
	free_list(list);
	list = make_list(vals, 5);
	printf("%d\n", ft_list_size(list));
	free_list(list);
	return (0);
}
