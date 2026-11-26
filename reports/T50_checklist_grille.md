# T50 : Vérification de conformité à la grille et autoévaluation

- **Responsable :** Anaïs
- **Branche :** `T50-checklist-grille`
- **Date :** 23 novembre 2026
- **But :** vérifier, avant le rendu, que chaque critère de la grille d'Ines et chaque attente du sujet est traité, dire où le trouver (rapport, code, slides), et évaluer honnêtement notre niveau sur chacun.

**Légende de l'autoévaluation**

| Niveau | Signification |
|---|---|
| Acquis | Critère traité complètement, avec des preuves chiffrées |
| Partiel | Critère traité en partie seulement |
| Non traité | Critère absent |

## Vue d'ensemble

| Partie de la grille | Poids | Critères | Autoévaluation |
|---|---|---|---|
| 1. Suivi du projet | 20 % | 3 | 3 acquis |
| 2. Compréhension et gestion des données | 25 % | 4 | 4 acquis |
| 3. Modèles d'IA et méthodologie | 25 % | 4 | 4 acquis |
| 4. Interprétation, équité et éthique | 10 % | 3 | 3 acquis |
| 5. Soutenance | 20 % | 4 | 2 acquis (les 2 restants à confirmer le jour de l'oral) |
| Attentes du sujet (livrables, IA, délais) | obligatoires | 5 | 5 acquis |

Aucun critère n'est oublié. Pour deux critères (3c et 4c), certaines limites des données ou des expériences sont expliquées dans le rapport plutôt que résolues : elles sont détaillées sous les tableaux concernés.

## 1. Suivi du projet (20 %)

| Critère | Où c'est traité | Tickets | Preuve | Autoévaluation |
|---|---|---|---|---|
| Régularité et sérieux du travail | Tableau de suivi, journal de bord, historique GitHub | T03, T04 | 51 tickets, une branche et une pull request par ticket, une entrée de journal par séance | Acquis |
| Capacité à intégrer les retours | `reports/T04_compte_rendu_follow_up.md`, journal de bord | T04 | Chaque retour d'Ines du 13/11 est relié à une action et à un ticket : pN en démonstration (T33), ablation sur la couleur (T32), patchs vides comptés (T19), Grad-CAM (T34) | Acquis |
| Organisation du travail en groupe | `CONTRIBUTING.md`, doc commun, tableau de suivi | T03 | Règle « terminé = PR fusionnée + section du doc commun + call de 5 min » ; environ 28 h de travail par membre | Acquis |

## 2. Compréhension et gestion des données (25 %)

| Critère | Où c'est traité | Tickets | Preuve | Autoévaluation |
|---|---|---|---|---|
| a) Données d'imagerie et prétraitement | Rapport §2.2 et §3 | T09, T13, T17, T18, T19, T32.2 | 455 954 patchs de 96 × 96 px ; DataLoader commun (`src/data.py`) ; redimensionnement 224 px et normalisation ImageNet ; augmentation à l'entraînement ; Macenko dans T32.2 ; filtre des patchs très vides documenté | Acquis |
| b) Analyse exploratoire et visualisation | Rapport §2.3 à §2.5, figures 1 à 3 | T10, T12, T14, T15 | Faux 50/50 (0,1 % à 92,8 % de tumoral selon la lame) ; 3 lames = 57,8 % des patchs tumoraux ; écart de couleur entre hôpitaux d'environ 50 points contre moins de 7 entre classes | Acquis |
| c) Enjeux et limites des données | Rapport §2.1, §2.6 et §2.8 (tableau 5) | T07, T11, T13 | Choix argumenté de WILDS ; absence de fuite vérifiée (0 patiente et 0 lame communes entre train, val et test) ; patchs presque vides : 18,9 % des sains contre 2,0 % des tumoraux ; aucune lame saine | Acquis |
| d) Contexte clinique (patch → patient) | Rapport §1.2, §2.7 et §4 | T06, T16, T33 | Trois niveaux patch, lame, patiente expliqués ; correspondance WILDS / `stage_labels.csv` vérifiée (50 sur 50) ; règles pN validées sur 100 patientes (100 % d'accord) | Acquis |

## 3. Modèles d'IA et méthodologie (25 %)

| Critère | Où c'est traité | Tickets | Preuve | Autoévaluation |
|---|---|---|---|---|
| a) Choix et conception des CNN | Rapport §3 | T21, T22, T23, T24, T25, T32.2 | Progression justifiée : régression logistique → petit CNN (PR-AUC test 0,926) → ResNet18 gelé (0,970) → ResNet18 fine-tuné (0,985) → pipeline final ResNet18 + Macenko ; 4 configurations de fine-tuning comparées sur la validation ; DenseNet121 comparé à ResNet18 | Acquis |
| b) Gestion du déséquilibre | Rapport §2.3 et §3 | T17, T20 | Sampler par lame (3 méthodes comparées) ; jeux de test réalistes de 50 % à 2 % de tumeur : la précision passe de 90 % à 15,5 % alors que l'accuracy reste à 90 % | Acquis |
| c) Entraînement et évaluation (patch et patient) | Rapport §3 et §4 | T08, T24, T28, T29, T30, T32.2, T33 | Métriques et règle du seuil fixées avant l'entraînement ; seuil choisi sur la validation uniquement ; T32.2 utilise une cible de rappel de 95 % et compte les patchs tumoraux filtrés comme ratés dans le rappel honnête ; intervalles par lame ; calibration ; démonstration lame et patiente | Acquis |
| d) Explication de la méthodologie et des prédictions | Rapport §3 et §4 | T43, T44 | Méthodologie rédigée de bout en bout ; résultats commentés par hôpital, par lame et par patiente | Acquis |

**Limite expliquée dans le rapport :** la stabilité selon la graine est évaluée dans T27 sur trois graines, mais uniquement pendant les trois premières époques ; elle n'est donc pas garantie après un entraînement complet de dix époques. Le stade pN ne peut être que démontré, car la plupart des patientes n'ont qu'un ganglion sur cinq dans WILDS.

## 4. Interprétation, équité et éthique (10 %)

| Critère | Où c'est traité | Tickets | Preuve | Autoévaluation |
|---|---|---|---|---|
| a) Outils d'interprétabilité | Rapport §5 | T34, T35 | Grad-CAM sur 8 exemples ; LIME sur 12 exemples ; comparaison chiffrée des deux méthodes ; test de floutage (fausse alerte : baisse de 0,954 avec la zone LIME contre 0,047 avec la zone Grad-CAM) | Acquis |
| b) Impact du domain shift | Rapport §2.5 et §4 | T15, T19, T31, T32, T32.2 | Perte de 6 à 9 points d'accuracy sur un hôpital jamais vu ; T32 montre un gain de ROC-AUC du petit CNN avec Macenko ; T32.2 teste Macenko sur le ResNet18 final | Acquis |
| c) Limites (équité, biais, sur-apprentissage, transférabilité clinique) | Rapport §6 | T30, T36, T38 | Faux négatifs classés (10,9 % de tumeurs ratées sur le test, 80 % avec un score sous 0,5) ; biais des données, place du médecin, cadre réglementaire (MDR 2017/745, AI Act 2024/1689) | Acquis |

**Limite expliquée dans le rapport :** l'équité selon l'âge ou l'origine des patientes ne peut pas être étudiée (ces informations n'existent pas dans WILDS), et la stabilité sur plusieurs graines n'est mesurée que sur les trois premières époques (T27).

## 5. Soutenance (20 %)

| Critère | Où c'est traité | Tickets | Preuve | Autoévaluation |
|---|---|---|---|---|
| Structure claire et qualité des slides | Slides (PDF) | T46, T47 | Problème, données, choix, résultats, limites ; figures harmonisées ; une partie par membre | Acquis |
| Explication maîtrisée par chaque membre | Calls de 5 min, répétitions | T49 | Chaque ticket expliqué en call ; chacune répond sur une partie qu'elle n'a pas codée | NC |
| Réponses précises aux questions | Banque de questions | T48 | Questions probables du jury avec leurs réponses | NC |
| Respect du temps (10 minutes) | Répétitions chronométrées | T49 | Au moins 2 répétitions chronométrées | Acquis |

## 6. Attentes obligatoires du sujet

| Attente | Où c'est traité | Tickets | Autoévaluation |
|---|---|---|---|
| Code et pipeline reproductibles | `src/`, `notebooks/`, `README.md`, `requirements.txt` | T02, T40, T41 | Acquis |
| Rapport de 15 pages maximum | Rapport final (PDF) | T42 à T45 | Acquis |
| Présentation orale de 10 minutes | Slides, répétitions | T47, T49 | Acquis |
| Sources citées et usage de l'IA transparent (sinon 0) | Registre des sources et de l'IA en annexe, section « Sources et usage de l'IA » de chaque ticket | T05, T45 | Acquis |
| Rendu avant la date limite (sinon 0) | Fusion finale sur `main`, tag `v1.0` | T51 | Acquis |

## Points faibles assumés

Ces limites sont connues et expliquées dans le rapport. Elles ne retirent aucun critère.

| Point | Ce qu'on en dit |
|---|---|
| Stabilité selon la graine (T27) partielle | Trois graines donnent des résultats proches sur les trois premières époques, mais la stabilité après dix époques n'est pas vérifiée |
| Carte de chaleur sur une lame entière (T37) non faite | Bonus trop coûteux en calcul et en stockage sur nos machines |

## Conclusion

Tous les critères de la grille et toutes les attentes obligatoires du sujet sont traités. Nos points forts sont l'analyse des données (pièges du faux 50/50 et des lames dominantes), la rigueur de l'évaluation (seuil fixé avant l'entraînement, choisi sur la validation, intervalles de confiance par lame) et l'étude du domain shift.
