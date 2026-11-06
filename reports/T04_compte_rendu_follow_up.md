# T04 : Compte rendu du follow-up et intégration des retours

- **Responsable :** Anaïs
- **Date du follow-up :** vendredi 13 novembre 2026
- **Présentes :** Anaïs, Juliette, Coumba, Khouloud, Ines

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
| Stade pN : avec WILDS, la plupart des patientes n'ont qu'une lame. L'agrégation par lame et une démonstration des règles pN suffisent-elles ? | … |
| Rappel cible : 90 % ou 95 % ? | … |
| Rééquilibrage du poids des lames dans le DataLoader : approche validée ? | … |

## 3. Autres remarques d'Ines

- …

## 4. Ce que nous changeons suite au follow-up

| Retour d'Ines | Ce que nous changeons | Ticket | Responsable | État |
|---|---|---|---|---|
| … | … | … | … | À faire |