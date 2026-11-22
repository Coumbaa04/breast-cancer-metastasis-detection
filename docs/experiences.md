# T26 — Suivi des expériences

Registre lisible directement dans le dépôt. Les checkpoints restent hors Git,
dans `~/camelyon_data/modeles/`.

## État du registre

Toutes les expériences du périmètre T21–T25 sont documentées. Il ne reste
aucune expérience partielle ou à exécuter dans ce registre.

## Expériences principales

| Ticket | Expérience | Split | N évaluation | Seuil | PR-AUC | ROC-AUC | Statut |
|---|---|---:|---:|---:|---:|---:|---|
| T21 | Baseline régression logistique | validation | 1 000 | 0,2 | 0,8997 | — | Documentée |
| T21 | Baseline régression logistique | test | 1 000 | 0,2 | 0,7136 | — | Documentée |
| T22 | Petit CNN | validation | 34 904 | 0,432 | 0,9130 | 0,9100 | Documentée |
| T22 | Petit CNN | test | 85 054 | 0,432 | 0,9260 | 0,9230 | Documentée |
| T23 | ResNet18 extracteur gelé | id_val | 33 560 | 0,5 | 0,9801 | 0,9767 | Documentée |
| T23 | ResNet18 extracteur gelé | validation | 34 904 | 0,5 | 0,9461 | 0,9398 | Documentée |
| T23 | ResNet18 extracteur gelé | test | 85 054 | 0,5 | 0,9698 | 0,9629 | Documentée |
| T24 | ResNet18 fine-tuning | validation | 34 904 | 0,5 | 0,9894 | 0,9875 | Documentée |
| T24 | ResNet18 fine-tuning | test | 85 054 | 0,5 | 0,9854 | 0,9811 | Documentée |
| T25 | DenseNet121 sur 3 000 patchs | validation fixe | 3 000 | 0,5 | 0,9607 | 0,9533 | Documentée |
| T25 | ResNet18 sur les mêmes 3 000 patchs | validation fixe | 3 000 | 0,5 | 0,9454 | 0,9375 | Documentée |

## Sources et sorties

- Sources principales : notebooks T21, T22, T23, T24 et T25.
- Checkpoints : `~/camelyon_data/modeles/`.
- Le registre tabulaire est aussi disponible dans [`experiences.csv`](experiences.csv).
- Le fichier Excel historique [`experiences.xlsx`](experiences.xlsx) est conservé,
  mais son affichage dépend du logiciel utilisé.
