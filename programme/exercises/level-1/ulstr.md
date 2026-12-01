# ulstr

- **Rank** : 02
- **Niveau** : 1
- **Difficulté** : easy
- **Langage** : C
- **Fichier attendu** : `ulstr.c`
- **Contraintes** : Fonctions autorisées : write

## Prototype

```c
int main(int argc, char **argv);
```

## Sujet (français)

```text
Nom du sujet      : ulstr
Fichiers attendus : ulstr.c
Fonctions autorisées : write
--------------------------------------------------------------------------------

Écris un programme qui prend une chaîne et inverse la casse de toutes ses
lettres. Les autres caractères restent inchangés.

Tu dois afficher le résultat suivi d'un '\n'.

Si le nombre d'arguments n'est pas 1, le programme affiche '\n'.

Exemples :

$>./ulstr "L'eSPrit nE peUt plUs pRogResSer s'Il staGne et sI peRsIsTent VAnIte et auto-justification." | cat -e
l'EspRIT Ne PEuT PLuS PrOGrESsER S'iL STAgNE ET Si PErSiStENT vaNiTE ET AUTO-JUSTIFICATION.$
$>./ulstr "S'enTOuRer dE sECreT eSt uN sIGnE De mAnQuE De coNNaiSSanCe.  " | cat -e
s'ENtoUrER De SecREt EsT Un SigNe dE MaNqUe dE COnnAIssANcE.  $
$>./ulstr "3:21 Ba  tOut  moUn ki Ka di KE m'en Ka fe fot" | cat -e
3:21 bA  ToUT  MOuN KI kA DI ke M'EN kA FE FOT$
$>./ulstr | cat -e
$
```

<details>
<summary>Sujet original (anglais)</summary>

```text
Assignment name  : ulstr
Expected files   : ulstr.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and reverses the case of all its letters.
Other characters remain unchanged.

You must display the result followed by a '\n'.

If the number of arguments is not 1, the program displays '\n'.

Examples :

$>./ulstr "L'eSPrit nE peUt plUs pRogResSer s'Il staGne et sI peRsIsTent VAnIte et auto-justification." | cat -e
l'EspRIT Ne PEuT PLuS PrOGrESsER S'iL STAgNE ET Si PErSiStENT vaNiTE ET AUTO-JUSTIFICATION.$
$>./ulstr "S'enTOuRer dE sECreT eSt uN sIGnE De mAnQuE De coNNaiSSanCe.  " | cat -e
s'ENtoUrER De SecREt EsT Un SigNe dE MaNqUe dE COnnAIssANcE.  $
$>./ulstr "3:21 Ba  tOut  moUn ki Ka di KE m'en Ka fe fot" | cat -e
3:21 bA  ToUT  MOuN KI kA DI ke M'EN kA FE FOT$
$>./ulstr | cat -e
$
```

</details>

## Exemples

```console
$> ./ulstr "L'eSPrit nE peUt plUs pRogResSer s'Il staGne et sI peRsIsTent VAnIte et auto-justification."
l'EspRIT Ne PEuT PLuS PrOGrESsER S'iL STAgNE ET Si PErSiStENT vaNiTE ET AUTO-JUSTIFICATION.$
```

```console
$> ./ulstr "S'enTOuRer dE sECreT eSt uN sIGnE De mAnQuE De coNNaiSSanCe.  "
s'ENtoUrER De SecREt EsT Un SigNe dE MaNqUe dE COnnAIssANcE.  $
```

```console
$> ./ulstr "3:21 Ba  tOut  moUn ki Ka di KE m'en Ka fe fot"
3:21 bA  ToUT  MOuN KI kA DI ke M'EN kA FE FOT$
```

```console
$> ./ulstr
(nouvelle ligne seulement)
```

---

[← Retour à la liste](../../EXERCICES.md)
