#include <stddef.h>

#include "list.h"

t_list	*sort_list(t_list *lst, int (*cmp)(int, int))
{
	t_list	*tmp;
	int		swap;

	if (!lst)
		return (NULL);
	swap = 1;
	while (swap)
	{
		swap = 0;
		tmp = lst;
		while (tmp->next)
		{
			if (!cmp(tmp->data, tmp->next->data))
			{
				swap = tmp->data;
				tmp->data = tmp->next->data;
				tmp->next->data = swap;
				swap = 1;
			}
			tmp = tmp->next;
		}
	}
	return (lst);
}
