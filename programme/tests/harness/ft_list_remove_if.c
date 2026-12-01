#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "ft_list.h"

void	ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)());

static int	cmp(void *a, void *b)
{
	return (strcmp((char *)a, (char *)b));
}

static char	*dup_str(char *s)
{
	char	*dup;
	int		len;
	int		i;

	len = 0;
	while (s[len])
		len++;
	dup = malloc(len + 1);
	if (!dup)
		return (NULL);
	i = 0;
	while (i < len)
	{
		dup[i] = s[i];
		i++;
	}
	dup[i] = '\0';
	return (dup);
}

static t_list	*make_list(char **strs, int n)
{
	t_list	*head;
	t_list	*new;
	int		i;

	head = NULL;
	i = n - 1;
	while (i >= 0)
	{
		new = malloc(sizeof(t_list));
		new->data = dup_str(strs[i]);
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
		printf("%s ", (char *)list->data);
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
		free(list->data);
		free(list);
		list = next;
	}
}

int	main(void)
{
	t_list	*list;
	char	*a[] = {"foo", "bar", "foo", "baz", "foo"};
	char	*b[] = {"foo", "foo"};
	char	*c[] = {"a", "b", "c"};
	char	*d[] = {"a", "x", "b", "x", "c"};

	list = NULL;
	ft_list_remove_if(&list, "foo", cmp);
	print_list(list);
	list = make_list(a, 5);
	ft_list_remove_if(&list, "foo", cmp);
	print_list(list);
	free_list(list);
	list = make_list(b, 2);
	ft_list_remove_if(&list, "foo", cmp);
	print_list(list);
	free_list(list);
	list = make_list(c, 3);
	ft_list_remove_if(&list, "x", cmp);
	print_list(list);
	free_list(list);
	list = make_list(d, 5);
	ft_list_remove_if(&list, "x", cmp);
	print_list(list);
	free_list(list);
	return (0);
}
