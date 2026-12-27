# 50 codes pour la France

Une proposition citoyenne : réécrire les codes français en 50 textes courts et lisibles, loi et règlement compris.

**Lire les codes : https://anonyme2704.github.io/50-codes-pour-la-france/**

> **Contribution citoyenne indépendante.** Les choix politiques suivent les positions publiques de David Lisnard, relevées au 22 décembre 2026. David Lisnard et Nouvelle Énergie n'ont ni demandé, ni relu, ni approuvé ce travail.
>
> Les textes ont été rédigés avec une intelligence artificielle et n'ont pas été relus par un juriste. Ils n'ont aucune valeur juridique et ne valent pas conseil.

> **Les 50 parties législatives ont été comparées article par article à l'ancien droit**, par une intelligence artificielle, puis confrontées à 3 617 décisions de justice réelles. Les 50 parties réglementaires (1 243 articles) ont été alignées sur les parties législatives finalisées, mais n'ont pas été comparées article par article aux anciens décrets et arrêtés. Le site indique l'état de chaque code.

## La règle suivie pour chaque choix

1. **Position publique connue :** le code l'écrit.
2. **Aucune position connue :** le code garde le droit actuel, en plus simple. Les autres idées sont conservées à part, comme options.
3. **Mesure qui exige de changer la Constitution, un traité ou une directive :** elle n'est pas dans les codes, mais en annexe.
4. **Mesure qui relève du budget ou de l'action du Gouvernement :** elle est signalée en annexe.
5. **Position connue seulement par la presse et qui change beaucoup le droit :** elle est signalée, sans être écrite.

Chaque décision figure au registre des choix, avec sa raison, l'idée écartée et ses réserves.

## Les limites à connaître

- **Tout l'ancien droit n'est pas réécrit.** Plus d'un ancien article de loi sur trois reste applicable par renvoi (22 970 sur 64 174) : des articles ordinaires que les nouveaux codes citent sans les réécrire, les lois organiques et des règles propres à l'outre-mer. La table de concordance dit ce que devient chaque ancien article.
- **Les contrôles automatiques ont une portée étroite.** Ils vérifient la numérotation, les renvois, les articles dits « maintenus » et le registre. Ils ne disent pas si une règle est bonne, complète ou conforme à la Constitution.
- **Les 50 codes ont été confrontés à 3 617 décisions de justice réelles.** Une première série de 400 décisions de 2026, puis une confrontation systématique sur 3 617 décisions (en double lecture contradictoire, avec relecture du sens des corrections) ont conduit à 326 corrections supplémentaires inscrites au registre des choix. La couverture reste toutefois inégale selon les codes, et des oublis peuvent subsister.
- **Les 50 parties législatives ont été comparées en entier à l'ancien droit.** Les 3 248 articles de loi des 50 codes ont été relus un par un, par une intelligence artificielle, face aux anciens articles : il a fallu en corriger 2 315 (peines fausses, exceptions perdues, infractions oubliées). Les 50 parties réglementaires (1 243 articles) ont été alignées sur ces parties législatives (310 ajustements supplémentaires), mais n'ont pas été comparées en entier aux anciens articles réglementaires, et aucun juriste n'a relu l'ensemble.
- **Certaines sources restent à vérifier.** C'est le cas de plusieurs lois qui ne sont dans aucun code, comme celle du 6 juillet 1989 sur les loyers. Le registre le signale.
- **Le relevé des positions peut être incomplet.** Il s'appuie sur le [programme de Nouvelle Énergie pour 2027](https://www.unenouvelleenergie.fr/notre-programme/), le Livre noir, les livrets et des déclarations, lus le 22 décembre 2026. Une position plus récente peut avoir changé.

## Contenu du dépôt

| Dossier | Contenu |
|---|---|
| `codes/` | les 50 codes, un fichier lisible par code |
| `donnees/codes/` | les mêmes textes, au format JSON : c'est la source à modifier |
| `donnees/choix.json` | le registre des choix |
| `donnees/positions.json` | le relevé des positions publiques |
| `donnees/concordance.json` | le sort des anciens articles |
| `docs/` | le site et le PDF |
| `outils/` | la vérification et la construction du site |

## Contribuer

Une erreur, une règle disparue, une position mal comprise ? Ouvrez une [issue](https://github.com/anonyme2704/50-codes-pour-la-france/issues) avec le code et le numéro de l'article. Voir [CONTRIBUTING.md](CONTRIBUTING.md).

Licence MIT.
