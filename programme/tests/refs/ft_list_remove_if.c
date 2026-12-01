#include <stdlib.h>
#include "ft_list.h"

void	ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)())
{
	t_list	*current;
	t_list	*previous;
	t_list	*next;

	current = *begin_list;
	previous = NULL;
	while (current)
	{
		next = current->next;
		if (cmp(current->data, data_ref) == 0)
		{
			if (previous)
				previous->next = next;
			else
				*begin_list = next;
			free(current->data);
			free(current);
		}
		else
			previous = current;
		current = next;
	}
}
