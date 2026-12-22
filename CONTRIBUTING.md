# Contribuer

## Signaler

Ouvrez une issue en indiquant :

- le code et le numéro de l'article ;
- ce qui ne va pas : erreur de droit, contradiction, règle disparue, position mal rapportée ;
- la source : article de loi, décision, déclaration publique avec sa date.

Il n'est pas nécessaire d'être juriste.

## Modifier un texte

1. Modifiez le fichier du code dans `donnees/codes/`. Ne modifiez pas `codes/` ni `docs/`, qui sont produits automatiquement.
2. Si la règle résulte d'un choix, ajoutez ou corrigez sa ligne dans `donnees/choix.json`.
3. Lancez les deux commandes suivantes, avec Python 3.10 ou plus récent :

   ```
   python outils/verifier.py
   python outils/construire.py
   ```

4. Proposez une pull request.

L'option `--pdf` de `construire.py` reconstruit aussi le PDF ; elle demande le module `reportlab`.

## Règles d'écriture

- Une règle se comprend à la première lecture. Un article traite un seul sujet.
- Un titre dit le sujet, sans argumenter.
- Un article de code ne nomme ni parti ni personnalité politique.
- Sans position publique connue, le texte suit le droit actuel. Une autre idée va dans le champ `option` du registre.
- La numérotation ne change pas : les renvois et la concordance en dépendent.
