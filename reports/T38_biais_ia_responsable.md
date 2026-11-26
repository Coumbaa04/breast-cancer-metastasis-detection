# T38 : Biais, limites et IA responsable

- **Responsable :** Anaïs
- **Branche :** `T38-biais-ia-responsable`
- **Pour qui :** contenu pour la section 6 du rapport (Discussion, limites et IA responsable), rédigée par Khouloud (T45)
- **S'appuie sur :** T10, T12, T15, T20 (données), T27 (stabilité), T29 (intervalles de confiance), T30 (calibration), T31 (domain shift), T32 (normalisation de couleur), T34 (Grad-CAM), T36 (faux négatifs)

---

## 1. Des données peu représentatives

La première limite de notre travail vient des données. Nous utilisons CAMELYON17-WILDS (Koh et al., 2021), dont toutes les images proviennent de cinq hôpitaux néerlandais. Cela correspond à une population, des pratiques et des équipements assez particuliers. Le jeu de données ne contient que 43 patientes et 50 lames (T10), et trois lames fournissent à elles seules 58 % des patchs tumoraux (T12). Le modèle apprend donc surtout les tumeurs de quelques patientes.

La répartition entre hôpitaux est aussi très inégale : les hôpitaux 3 et 4 représentent 82 % des patchs d'entraînement (T10). Comme les couleurs des images changent d'un hôpital à l'autre (T15), le modèle risque d'apprendre surtout l'apparence de ces deux hôpitaux.

De plus, les données contiennent autant de patchs sains que tumoraux, dans chaque hôpital (T10), ce qui n'est pas le cas en réalité. Dans T20, nous avons montré que sur un test plus réaliste, avec 2 % de cancer, la précision baisse fortement alors que le rappel reste stable. Les scores obtenus sur le test officiel sont donc plus optimistes que ce que l'on obtiendrait à l'hôpital.

Enfin, les données ne donnent aucune information sur l'âge des patientes, leur origine ou le type de tumeur. Nous ne pouvons donc pas vérifier si le modèle fonctionne aussi bien pour toutes les patientes. C'est une limite d'équité que nous pouvons seulement signaler.

## 2. Une baisse de performance d'un hôpital à l'autre

Rien ne garantit que le modèle fonctionnerait dans un autre hôpital, par exemple en France. Nos résultats montrent déjà cette difficulté :

- **Changement d'hôpital :** avec le petit CNN, l'accuracy baisse de 6 à 9 points sur un hôpital que le modèle n'a pas vu. Les erreurs ne sont pas les mêmes selon l'hôpital : beaucoup de fausses alertes à l'hôpital 1 (27 % des patchs sains), et beaucoup de tumeurs ratées à l'hôpital 2 (24 %) (T31).
- **Objectif de rappel non atteint :** avec la règle à 95 %, le seuil choisi sur l'hôpital 1 ne détecte que 89,1 % des tumeurs de l'hôpital 2. Le modèle y rate donc 10,9 % des tumeurs, contre 3,6 à 7,4 % pour les hôpitaux vus à l'entraînement (T36).
- **Incertitude des résultats :** le test ne contient que 10 patientes. Avec la règle à 90 %, le rappel du modèle final est de 81,4 %, mais avec d'autres patientes il pourrait se situer entre 54 % et 89 % (intervalle de confiance à 95 %, bootstrap par lame, T29).

## 3. Les cas où le modèle se trompe

L'analyse des faux négatifs (T36, règle à 95 %) permet de mieux comprendre quels cancers le modèle rate :

- **Certaines lames sont beaucoup plus difficiles :** le modèle rate 90 % des tumeurs de la lame 24, 47 % de la lame 26 et 35 % de la lame 22.
- **Les tumeurs d'aspect inhabituel sont plus souvent ratées :** 2 cancers ratés sur 3 sont plus sombres ou plus clairs que presque tous les cancers bien détectés. Le modèle semble avoir appris un type de tumeur en particulier, et il a du mal avec celles qui s'en éloignent.
- **Changer le seuil ne suffirait pas :** 80 % des cancers ratés ont un score inférieur à 0,5, et 15 % un score inférieur à 0,01. Dans ces cas, le modèle est presque certain, à tort, que le patch est sain.
- **Certains labels peuvent être discutables :** une partie des patchs ratés contient surtout de la graisse ou du tissu fibreux, alors qu'ils se trouvent dans des zones annotées comme tumorales. Seul un pathologiste pourrait le confirmer.
- **Le modèle voit peu de contexte :** il analyse un carré de 96 × 96 pixels, alors que le médecin observe toute la lame à plusieurs niveaux de zoom.

## 4. Fiabilité des scores et sur-apprentissage

- **Les scores ne sont pas toujours de vraies probabilités.** Ils sont très concentrés près de 0 et de 1. Aux extrêmes, ils sont plutôt fiables, mais entre les deux ils sont instables. Un score de 0,6 ne veut donc pas forcément dire « 60 % de chances d'être un cancer » (T30, mesuré sur un échantillon de 1 500 patchs).
- **La stabilité d'un entraînement à l'autre** est bonne dans T27 sur trois graines pendant les trois premières époques (AP moyenne de 98,38 %, écart-type de 0,044 point), mais elle n'est pas vérifiée après un entraînement complet de dix époques. Les écarts importants entre les hôpitaux connus et inconnus (T31) montrent déjà que le modèle dépend en partie des hôpitaux d'entraînement.

## 5. La place du médecin

Notre outil est pensé pour aider le médecin, pas pour décider à sa place. Cette aide présente toutefois deux risques :

- **Trop faire confiance à l'outil :** si l'outil indique « sain », le médecin peut avoir tendance à moins vérifier. Or le modèle se trompe parfois en étant très sûr de lui (score inférieur à 0,01 pour 15 % des cancers ratés), et c'est l'erreur la plus grave.
- **Se lasser des alertes :** si l'outil déclenche trop de fausses alertes, le médecin risque de finir par les ignorer. Avec la règle à 95 %, le modèle signale 1,7 % des patchs sains de l'hôpital de test. Sur une lame réaliste avec 2 % de cancer, cela ferait environ une fausse alerte pour chaque vrai cancer (estimation à partir de T36).

Les cartes de chaleur comme Grad-CAM aident à voir où le modèle regarde, mais elles peuvent aussi rassurer à tort. Sur certaines fausses alertes, le modèle regarde une zone en bordure ou une simple transition de couleur (T34). Or une explication, même mal comprise, pousse souvent à suivre la recommandation de l'outil (Bansal et al., 2021). Dans tous les cas, le diagnostic reste sous la responsabilité du médecin.

## 6. Les précautions avant une utilisation réelle

Avant d'utiliser ce type d'outil à l'hôpital, plusieurs étapes seraient nécessaires :

- **Le tester sur d'autres données :** d'autres hôpitaux, d'autres pays et d'autres scanners, puis dans une vraie étude clinique.
- **Régler le seuil pour chaque hôpital**, puisque nous avons vu qu'il ne se transpose pas bien (T29, T36).
- **Réduire les différences de couleur entre hôpitaux :** la normalisation de Macenko a aidé le petit CNN (T32) et a ensuite été intégrée et évaluée sur le ResNet18 final (T32.2). Ce résultat repose toutefois sur un seul entraînement et une seule image de référence ; il devrait être confirmé sur d'autres graines et d'autres données.
- **Faire vérifier les cas ratés par un pathologiste**, pour distinguer les vraies erreurs du modèle des labels discutables.
- **Suivre les performances dans le temps**, par exemple après un changement de scanner ou de protocole de coloration.
- **Respecter le cadre réglementaire :** un logiciel d'aide au diagnostic est un dispositif médical, soumis au marquage CE (règlement (UE) 2017/745). L'AI Act (règlement (UE) 2024/1689) le classe parmi les systèmes à haut risque, qui doivent notamment prévoir une supervision humaine et une documentation claire.
- **Documenter l'outil :** usage prévu, données d'entraînement, performances par hôpital, limites et mises en garde.

---

## Sources

- Bansal G. et al. (2021). Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance. *CHI '21*.
- Koh P. W. et al. (2021). WILDS: A Benchmark of in-the-Wild Distribution Shifts. *ICML*.
- Règlement (UE) 2017/745 relatif aux dispositifs médicaux.
- Règlement (UE) 2024/1689 établissant des règles harmonisées concernant l'intelligence artificielle (AI Act).
- Tickets internes : T10, T12, T15, T20, T27, T29, T30, T31, T32, T34, T36.
