# ft_atoi_base

- **Rank** : 02
- **Niveau** : 3
- **Difficulté** : medium
- **Langage** : C
- **Fichier attendu** : `ft_atoi_base.c`
- **Contraintes** : Fonctions autorisées : None

## Prototype

```c
int ft_atoi_base(const char *str, int str_base);
```

## Sujet (français)

```text
Nom du sujet      : ft_atoi_base
Fichiers attendus : ft_atoi_base.c
Fonctions autorisées : aucune
--------------------------------------------------------------------------------

Écris une fonction qui convertit la chaîne str (base N <= 16) en un entier
(base 10) et le renvoie.

Les caractères reconnus en entrée sont : 0123456789abcdef
Ceux-ci doivent bien sûr être limités à la base demandée. Par exemple, la base
4 reconnaît "0123" et la base 16 reconnaît "0123456789abcdef".

Les lettres majuscules doivent aussi être reconnues : "12fdb3" est identique à
"12FDB3".

Les signes moins ('-') ne sont interprétés que s'ils sont le premier caractère
de la chaîne.

Ta fonction doit être déclarée ainsi :

int	ft_atoi_base(const char *str, int str_base);
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : ft_atoi_base
Expected files   : ft_atoi_base.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that converts the string argument str (base N <= 16)
to an integer (base 10) and returns it.

The characters recognized in the input are: 0123456789abcdef
Those are, of course, to be trimmed according to the requested base. For
example, base 4 recognizes "0123" and base 16 recognizes "0123456789abcdef".

Uppercase letters must also be recognized: "12fdb3" is the same as "12FDB3".

Minus signs ('-') are interpreted only if they are the first character of the
string.

Your function must be declared as follows:

int	ft_atoi_base(const char *str, int str_base);
```

</details>

---

[← Retour à la liste](../../EXERCICES.md)
