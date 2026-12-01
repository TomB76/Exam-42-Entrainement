#include <stdio.h>
#include <stdlib.h>
#include "list.h"

t_list	*sort_list(t_list *lst, int (*cmp)(int, int));

static int	ascending(int a, int b)
{
	return (a <= b);
}

static int	descending(int a, int b)
{
	return (a >= b);
}

static t_list	*make_list(int *vals, int n)
{
	t_list	*head;
	t_list	*new;
	int		i;

	head = NULL;
	i = n - 1;
	while (i >= 0)
	{
		new = malloc(sizeof(t_list));
		new->data = vals[i];
		new->next = head;
		head = new;
		i--;
	}
	return (head);
}

static void	print_list(t_list *list)
{
	while (list)
	{
		printf("%d ", list->data);
		list = list->next;
	}
	printf("\n");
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
	int		a[] = {3, 1, 2, 3, -5};
	int		b[] = {1};
	int		c[] = {5, 4, 3, 2, 1};
	t_list	*list;

	list = make_list(a, 5);
	list = sort_list(list, ascending);
	print_list(list);
	free_list(list);
	list = make_list(b, 1);
	list = sort_list(list, ascending);
	print_list(list);
	free_list(list);
	list = make_list(c, 5);
	list = sort_list(list, descending);
	print_list(list);
	free_list(list);
	list = sort_list(NULL, ascending);
	print_list(list);
	return (0);
}
