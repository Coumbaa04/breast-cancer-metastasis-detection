# T04 : Compte rendu du follow-up et intégration des retours

- **Responsable :** Anaïs
- **Date du follow-up :** vendredi 13 novembre 2026
- **Présentes :** Anaïs, Juliette, Coumba, Khouloud, Ines
- **Temps restant avant le rendu :** environ 2 semaines

## 1. Ce que nous avons présenté

### Organisation

- Tableau de suivi : 51 tickets, un responsable par ticket, statuts à jour
- Repo GitHub : une branche et une pull request par ticket
- Doc commun : une section par ticket + un call de 5 minutes pour que chaque membre maîtrise tout le projet

### Avancement

Le projet est découpé en 8 phases. Nous sommes à la jonction entre les données et le modèle.

| Phase | État |
|---|---|
| 1. Organisation | Terminée |
| 2. Compréhension du problème | Terminée |
| 3. Données | Presque terminée |
| 4. Modèle | En cours (DataLoader) |
| 5. Évaluation | À venir |
| 6. Interprétabilité | À venir |
| 7. Éthique | À venir |
| 8. Livrables | À venir |

### Découvertes et évolutions de l'approche

- Le 50/50 sain/tumoral n'existe qu'au total et par hôpital, pas par lame : 3 lames donnent 58 % des patchs tumoraux (T12).
- Décision : rééquilibrer le poids des lames dans le DataLoader, uniquement à l'entraînement (T17).
- T10 corrigé suite à cette découverte.
- T20 (déséquilibre réaliste) reporté après T17, pour s'appuyer sur le DataLoader.

## 2. Nos questions et les réponses d'Ines

| Question | Réponse d'Ines |
|---|---|
| Stade pN : avec WILDS, la plupart des patientes n'ont qu'une lame. L'agrégation par lame et une démonstration des règles pN suffisent-elles ? | Une métrique « maison » estimant le stade pN (avec ses limites) est une bonne idée, mais **ce n'est pas essentiel**. Dans la vraie vie, cela demanderait de travailler avec des experts médicaux. À faire seulement si cela prend peu de temps ; sinon, on peut le laisser de côté. |
| Rappel cible : 90 % ou 95 % ? | Réfléchir aux métriques est une bonne chose : **le choix des métriques sera évalué**. Abaisser le seuil pour limiter les faux négatifs est validé, c'est ce qu'il faut faire en contexte médical. Il n'existe pas de bon seuil universel : il dépend de nos données (et changera si la coloration ou la sélection des données change). Attention à ne pas aller trop loin : un seuil qui classe tout le monde comme malade est aussi un problème. |
| Rééquilibrage du poids des lames dans le DataLoader : approche validée ? | Pas de bonne ou de mauvaise réponse, l'approche est acceptable. En revanche, **chaque choix sur les données (découpage, coloration, suppression, rééquilibrage) doit être justifié par un test** : test statistique, ou comparaison des performances avec et sans. « C'est un choix » ne suffit pas. Avec le temps restant, tester 2 ou 3 hypothèses, pas 10. |
| *(Juliette)* Est-ce une bonne pratique de retirer les patchs contenant plus de 50 % de vide (fond blanc) ? | Choix méthodologique **tout à fait défendable**. Le dataset a déjà été très fortement réduit par tous les groupes, donc supprimer des patchs peu informatifs ne pose pas de problème dans le cadre du projet. Piste facultative : regarder dans la littérature si les zones blanches ont un intérêt (par exemple comme premier filtre, une image très blanche étant plus souvent saine). |
| *(Coumba)* Notre repo GitHub a été créé avant l'espace projet d'Epitech. Faut-il migrer ? | Ines **préfère un accès direct à notre repo GitHub**. S'il y a une obligation de dépôt sur la plateforme Epitech (même un simple PDF), la respecter et envoyer le lien du repo à côté. Les modalités de dépôt seront précisées plus tard (nouvelle plateforme cette année, rendu dans 2 semaines). |
| *(Coumba)* Grad-CAM : faut-il l'avancer dans le pipeline ? | Oui : appliquer Grad-CAM **dès un premier modèle**, pour voir ce qu'il regarde. Cela aidera à décider si la normalisation de couleur est utile ou s'il faut une autre approche. Comparer les images à l'œil nu (« les couleurs se ressemblent maintenant ») n'est pas une justification suffisante, ni pour un médecin ni pour un data scientist. |

## 3. Autres remarques d'Ines

- Les slides étaient très claires et le code semble méthodique. Pas de commentaire négatif : le projet avance bien.
- Mieux vaut **peu d'analyses menées jusqu'au bout et comprises par les 4 membres** que beaucoup de modèles et d'architectures sans interprétation (15 CNN, 10 architectures…).
- Il faut maintenant faire nos choix et les assumer.
- Il manque le calcul du nombre de patchs concernés par la suppression des patchs « vides » (point soulevé pendant l'échange avec Juliette).

## 4. Ce que nous changeons suite au follow-up

| Retour d'Ines | Ce que nous changeons | Ticket | Responsable | État |
|---|---|---|---|---|
| Le stade pN n'est pas essentiel | Le passer en priorité basse : à faire seulement s'il reste du temps, avec ses limites expliquées dans le rapport | À préciser | À attribuer | À faire |
| Chaque choix sur les données doit être justifié par un test | Pour le rééquilibrage par lame : entraîner avec et sans, comparer rappel et PR-AUC sur la validation | T17 | Coumba | À faire |
| Pareil pour la couleur ; l'œil nu ne suffit pas | Comparer les performances avec et sans augmentation/normalisation, par hôpital | T18, T19 | Coumba / Juliette | À faire |
| Seuil dépendant des données, sans aller jusqu'à « tout le monde malade » | Garder la règle du seuil (meilleure précision au rappel cible), vérifier que la précision reste acceptable, et justifier le choix du rappel cible dans le rapport | T08 | Khouloud | À faire |
| Retirer les patchs vides est acceptable | Compter le nombre et la proportion de patchs concernés (au total, par hôpital, par classe) avant de décider | T13 | Juliette | À faire |
| Grad-CAM dès un premier modèle | Ajouter un Grad-CAM sur le premier modèle, avant de trancher sur la normalisation | T18 | Coumba | À faire |
| Préférence pour l'accès au repo GitHub | Donner accès au repo à Ines ; vérifier les obligations de dépôt sur la plateforme Epitech | — | Coumba | À faire |
| Peu d'analyses, mais maîtrisées par toutes | Maintenir la règle doc commun + call de 5 minutes pour chaque ticket | — | Toutes | En cours |
