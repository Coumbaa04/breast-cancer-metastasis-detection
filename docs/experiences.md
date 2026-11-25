# T26 — Suivi des expériences

Registre lisible directement dans le dépôt. Les checkpoints restent hors Git,
dans `~/camelyon_data/modeles/`.

## État du registre

Les expériences principales T21–T25 sont documentées. Le registre inclut aussi
le pipeline final T32.2, entraîné avec les décisions retenues sur les couleurs,
les patchs presque vides et le seuil de rappel. Les chiffres T32.2 ne sont pas
directement comparables aux anciennes expériences T24/T29/T30/T34/T36, car le
filtre T19 et un protocole de seuil différent sont utilisés.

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

## Pipeline final retenu — T32.2

T32.2 reprend le ResNet18 fine-tuné de T24 en ajoutant les décisions finales :
normalisation Macenko, filtre des patchs contenant plus de 60 % de pixels vides,
augmentations géométriques sans augmentation de couleur et cible de rappel de
95 %. Le seuil `0,017` est choisi sur la validation puis appliqué au test.

| Ticket | Expérience | Split | N après filtre | Seuil | PR-AUC | ROC-AUC | Rappel | Sortie |
|---|---|---:|---:|---:|---:|---:|---:|---|
| T32.2 | ResNet18 fine-tuné + Macenko | validation | 33 413 | 0,017 | 0,9847 | 0,9805 | 95,0 % | `T32_2_resnet_macenko.pt` |
| T32.2 | ResNet18 fine-tuné + Macenko | test | 76 808 | 0,017 | 0,9892 | 0,9837 | 97,0 % | `T32_2_resnet_macenko.pt` |

En comptant comme ratés les 338 patchs tumoraux retirés par le filtre sur le
test, le rappel honnête de T32.2 est de 96,3 %. Le modèle est retenu comme
pipeline final du projet, mais sa supériorité sur T24 n'a pas été démontrée par
une comparaison appariée sur exactement les mêmes patchs.

## Sources et sorties

- Sources principales : notebooks T21, T22, T23, T24, T25 et T32.2.
- Checkpoints : `~/camelyon_data/modeles/`.
- Le registre tabulaire est aussi disponible dans [`experiences.csv`](experiences.csv).
- Le fichier Excel historique [`experiences.xlsx`](experiences.xlsx) est conservé,
  mais son affichage dépend du logiciel utilisé.
