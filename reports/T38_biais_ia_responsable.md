# T38 : Biais, limites et IA responsable

- **Responsable :** Anaïs
- **Branche :** `T38-mise-a-jour`
- **Pour qui :** contenu pour la section 6 du rapport (Discussion, limites et IA responsable), rédigée par Khouloud (T45)
- **S'appuie sur :** T10, T12, T13, T14, T15, T19, T20 (données), T24, T32.2 (modèles), T29 (intervalles de confiance), T30 (calibration), T31 (domain shift), T32 (normalisation de couleur), T33 (niveau lame et stade pN), T34, T35 (interprétabilité), T36 (faux négatifs)

**Quel modèle ?** Le **modèle final** est celui de **T32.2** : le ResNet18 de T24 réentraîné avec la normalisation de Macenko, sans les patchs presque vides, et un seuil choisi pour trouver 95 % des tumeurs de la validation. Plusieurs analyses (T29, T30, T33, T34, T35, T36) ont été faites **avant**, sur le ResNet18 de T24 sans Macenko. Elles sont signalées comme telles ci-dessous. Elles décrivent un modèle très proche, mais leurs chiffres ne s'appliquent pas tels quels au modèle final.

---

## 1. Des données peu représentatives

La première limite de notre travail vient des données. Nous utilisons CAMELYON17-WILDS (Koh et al., 2021), dont toutes les images proviennent de cinq hôpitaux néerlandais. Cela correspond à une population, des pratiques et des équipements assez particuliers.

- **Très peu de patientes.** Le jeu de données ne contient que 43 patientes et 50 lames (T10). 37 patientes n'ont qu'une seule lame (T12).
- **Les tumeurs viennent de quelques patientes.** Trois lames fournissent à elles seules 58 % des patchs tumoraux (T12). À l'entraînement, les lames 48 et 38 représentent 35 % des patchs. Au test, la lame 28 en représente 37 % (T12). Le modèle apprend donc surtout les tumeurs de quelques patientes, et le score du test dépend beaucoup d'une seule d'entre elles.
- **Des hôpitaux de tailles très inégales.** Les hôpitaux 3 et 4 représentent 82 % des patchs d'entraînement (T10, T15). Or la couleur des images change beaucoup plus d'un hôpital à l'autre que d'une classe à l'autre : 48 à 57 points d'écart de couleur moyenne entre hôpitaux, contre moins de 7 entre patchs sains et tumoraux (T14, T15). Le modèle risque donc d'apprendre surtout l'apparence de ces deux hôpitaux.
- **Un équilibre artificiel.** Chaque hôpital contient autant de patchs sains que tumoraux (T10), et aucune lame de WILDS n'est saine : toutes contiennent une métastase (T33). En réalité, la tumeur est rare et beaucoup de ganglions sont sains. Dans T20, sur un test rendu plus réaliste (2 % de patchs tumoraux), la précision baisse fortement (de 99,6 % à 84,5 % avec le modèle de T24), alors que le rappel ne bouge pas. Les scores du test officiel sont donc plus optimistes que ce qu'on obtiendrait à l'hôpital.
- **Un raccourci possible : « vide = sain ».** Les patchs presque vides (graisse, fond) sont presque tous sains : 18,9 % des sains contre 2,0 % des tumoraux (T13). Ce lien est prouvé dans les 5 hôpitaux (test du khi-deux, T19). Le modèle pourrait donc apprendre « clair = sain » au lieu de reconnaître la tumeur. Le modèle final retire ces patchs (plus de 60 % de pixels vides), mais ce filtre écarte aussi 0,2 à 2,2 % des patchs tumoraux selon l'hôpital (T19, T32.2).
- **Aucune information sur les patientes.** Les données ne donnent ni l'âge des patientes, ni leur origine, ni le type de tumeur. Nous ne pouvons donc pas vérifier si le modèle fonctionne aussi bien pour toutes les patientes. C'est une limite d'équité que nous pouvons seulement signaler.

## 2. Une baisse de performance d'un hôpital à l'autre

Rien ne garantit que le modèle fonctionnerait dans un autre hôpital, par exemple en France. Nos résultats montrent déjà cette difficulté :

- **Changement d'hôpital :** avec le petit CNN, l'accuracy baisse de 5,7 à 9,4 points sur un hôpital que le modèle n'a pas vu. Les erreurs ne vont pas dans le même sens selon l'hôpital : beaucoup de fausses alertes à l'hôpital 1 (27,4 % des patchs sains), et beaucoup de tumeurs ratées à l'hôpital 2 (rappel de 76,4 %, contre 82,8 % sur les hôpitaux connus) (T31). Cette perte est probablement un peu surestimée, car les patchs des hôpitaux connus viennent des mêmes lames que l'entraînement (T31).
- **Un seuil qui se transpose mal :** le seuil est choisi sur l'hôpital 1 (validation), puis appliqué à l'hôpital 2 (test). Avant Macenko, la cible de rappel n'était jamais tenue sur le test : 90 % visés donnaient 76 % avec le petit CNN (T22) et 81,4 % avec le ResNet18 de T24 (T20). 95 % visés donnaient 89,1 % (T36).
- **La normalisation de couleur aide.** Macenko rapproche fortement les couleurs de l'hôpital de test de celles d'un hôpital d'entraînement (distance de 28,9 à 1,8, T19). Avec le petit CNN, elle fait passer la ROC-AUC du test de 92,5 % à 98,0 % (T32). Le modèle final, qui l'utilise, tient la cible sur le test : **97,0 %** de rappel pour 95 % visés (T32.2). Ce gain par rapport à T24 n'a toutefois pas été démontré : les deux modèles n'ont pas été comparés sur les mêmes patchs avec un intervalle de confiance de l'écart (T32.2).
- **Un rappel qui n'est pas garanti :** le test ne contient que 10 lames, donc 10 patientes. Avec d'autres patientes, le rappel du modèle final pourrait descendre à **91,6 %** (intervalle de confiance à 95 % : [91,6 ; 98,6], bootstrap par lame). La précision est encore plus incertaine : [53,2 ; 94,6] (T32.2). Avec le modèle de T24, l'intervalle du rappel allait de 54 % à 89 % (T29).
- **Le rappel le plus honnête est plus bas.** Si on compte comme ratés les patchs tumoraux écartés par le filtre des patchs vides, le rappel du modèle final passe à 96,3 % sur le test, et à **92,9 % sur la validation**, sous la cible (T32.2). Dans un vrai hôpital, ces patchs ne seraient pas analysés.

## 3. Les cas où le modèle se trompe

**Au niveau du patch (modèle final, T32.2) :**

- **Certaines lames sont beaucoup plus difficiles.** 6 lames sur 10 ont un rappel d'au moins 98,7 %, mais le modèle ne trouve que 76,6 % des tumeurs de la lame 24, 77,2 % de la lame 26 et 90,8 % de la lame 22. Ce sont les mêmes lames difficiles qu'avec T24, qui en ratait encore plus (90 %, 47 % et 35 % de tumeurs ratées, T36). Pour une patiente, c'est le rappel de sa lame qui compte, pas la moyenne.
- **Les erreurs sont presque toujours « sûres d'elles ».** 80,9 % des tumeurs ratées ont un score inférieur à 0,01 : le modèle est presque certain, à tort, que le patch est sain. Changer le seuil ne suffirait donc pas à les rattraper.
- **C'est la forme qui pose problème, pas la couleur.** La plupart des tumeurs ratées sont remplies de petites cellules rondes, foncées et serrées, qui ressemblent à du tissu de ganglion normal. Macenko harmonise la couleur, mais ne peut rien contre une ressemblance de forme (T32.2, T35, T36).
- **Certains labels peuvent être discutables.** Une partie des patchs ratés contient surtout de la graisse ou du tissu fibreux, alors qu'ils se trouvent dans une zone annotée comme tumorale (T35, T36). La décision « sain » du modèle n'est pas absurde sur ces patchs. Seul un pathologiste pourrait trancher.
- **Le modèle voit peu de contexte.** Il analyse un carré de 96 × 96 pixels, alors que le médecin observe toute la lame à plusieurs niveaux de zoom.

**Au niveau de la lame et de la patiente (modèle de T24, T33) :** ce sont ces niveaux qui comptent pour le médecin. Le passage par lame **amplifie les faiblesses du modèle** :

- Le type de métastase (cellules isolées, micro- ou macro-métastase) est juste pour **60 % des lames** seulement, contre 80 % avec une détection parfaite. La micro-métastase est la classe la plus difficile.
- **7 erreurs sur 8 sous-estiment la gravité** : la lame est classée dans un type moins grave que le vrai. Pour le stade pN, 3 erreurs sur 4 le sous-estiment aussi (par exemple pN2 au lieu de pN1). C'est le sens le plus dangereux, car il pourrait conduire à un traitement moins adapté.
- **On ne sait pas si le modèle reconnaîtrait une lame saine.** Toutes les lames ont quelques fausses alertes, et une lame est déclarée « atteinte » dès qu'un patch est signalé. Une lame saine serait donc probablement déclarée atteinte. Comme WILDS ne contient aucune lame saine, on ne peut pas le mesurer.
- **Le stade pN ne peut être que démontré.** La plupart des patientes n'ont qu'un ganglion sur cinq dans WILDS. Le stade est donc surtout calculé à partir des vrais labels des autres ganglions (T12, T33).

## 4. Fiabilité des scores et sur-apprentissage

- **Un seuil très bas et fragile.** Pour trouver 95 % des tumeurs de la validation, le modèle final doit déclarer « tumoral » tout patch dont le score dépasse **0,017** (T32.2). Le moindre décalage des scores dans un nouvel hôpital pourrait donc faire basculer beaucoup de patchs. Le modèle de T24 avait, lui, un seuil de 0,983 pour 90 % visés (T20) : selon le modèle et la cible, le seuil change complètement.
- **Les scores ne sont pas toujours de vraies probabilités.** Avec le modèle de T24, ils sont très concentrés près de 0 et de 1, plutôt fiables aux extrêmes mais instables entre les deux. Un score de 0,6 ne veut donc pas forcément dire « 60 % de chances d'être un cancer » (T30, mesuré sur un échantillon de 1 500 patchs). La calibration du modèle final n'a pas été vérifiée.
- **Chaque modèle n'a été entraîné qu'une fois.** La stabilité d'un entraînement à l'autre (T27) n'a pas été mesurée. Le petit CNN réentraîné sur un autre ordinateur donne déjà des scores un peu différents (T31).
- **Des signes de dépendance à l'entraînement.** Les écarts entre hôpitaux connus et inconnus (T31) et la place de deux lames dans 35 % des patchs d'entraînement (T12) montrent que le modèle dépend en partie des patientes et des hôpitaux vus à l'entraînement. Pour le modèle final, la validation sert à la fois à choisir la meilleure époque et le seuil (T32.2) : le test reste le seul hôpital complètement inconnu.
- **Des règles différentes selon les tickets.** Le seuil vise 90 % de rappel dans T20, T29, T33 et T34, 95 % dans T36 et T32.2, et 98 % dans T28. Le filtre des patchs vides n'est appliqué que dans T32.2. Les nombres de tumeurs ratées ne sont donc pas directement comparables d'un ticket à l'autre.

## 5. La place du médecin

Notre outil est pensé pour aider le médecin, pas pour décider à sa place. Cette aide présente toutefois deux risques :

- **Trop faire confiance à l'outil.** Si l'outil indique « sain », le médecin peut avoir tendance à moins vérifier. Or, quand le modèle final rate une tumeur, il est presque toujours très sûr de lui (score inférieur à 0,01 pour 80,9 % des tumeurs ratées, T32.2). C'est l'erreur la plus grave.
- **Se lasser des alertes.** Le modèle final signale **15,5 %** des patchs sains de l'hôpital de test, soit environ 1 sur 6 (T32.2). Sur une lame réaliste avec 2 % de cancer, cela ferait **environ 8 fausses alertes pour chaque vrai cancer**, et seulement 11 % des alertes seraient justes (estimation à partir des taux de T32.2, avec la méthode de T20). Le médecin risque de finir par ignorer les alertes.

Il y a donc un **compromis à assumer** entre ces deux risques. Avec le modèle de T24 et une cible de 90 %, il y avait très peu de fausses alertes (0,18 pour 1 vrai cancer à 2 % de tumeur), mais 1 tumeur sur 5 était ratée à l'hôpital de test (T20). Le modèle final rate beaucoup moins de tumeurs, au prix de nombreuses fausses alertes. Ce compromis devrait être choisi avec des pathologistes, selon l'usage visé, par exemple un tri des lames à relire en priorité.

**Les explications doivent être lues avec prudence.** Les cartes de chaleur aident à voir où le modèle regarde, mais elles peuvent aussi rassurer à tort :

- sur certaines fausses alertes, Grad-CAM désigne une zone en bordure ou une simple transition de couleur (T34) ;
- deux méthodes d'explication (Grad-CAM et LIME) désignent souvent des zones différentes : leurs zones importantes ne se recouvrent qu'à 22 %, contre 11 % au hasard (T35). Une seule carte ne suffit donc pas pour affirmer « le modèle regarde ici » ;
- quand le score est proche de 0, les cartes n'ont pas de sens. C'est justement le cas de presque toutes les tumeurs ratées (T35) ;
- le modèle peut être trompé par une texture artificielle : flouter 20 % d'un patch sain au hasard peut faire passer son score de 0 à 0,98 (T35).

Or une explication, même mal comprise, pousse souvent à suivre la recommandation de l'outil (Bansal et al., 2021). Dans tous les cas, le diagnostic reste sous la responsabilité du médecin.

## 6. Les précautions avant une utilisation réelle

Avant d'utiliser ce type d'outil à l'hôpital, plusieurs étapes seraient nécessaires :

- **Le tester sur d'autres données :** d'autres hôpitaux, d'autres pays et d'autres scanners, puis dans une vraie étude clinique.
- **Le tester sur des patientes complètes :** les 5 ganglions de chaque patiente, y compris des lames saines (disponibles dans CAMELYON17 complet, pas dans WILDS). C'est indispensable pour mesurer les fausses alertes au niveau de la lame et pour calculer un vrai stade pN (T33).
- **Régler et vérifier le seuil pour chaque hôpital**, puisqu'il se transpose mal (T20, T31, T36). Avec un seuil aussi bas que 0,017 (T32.2), un contrôle régulier est indispensable.
- **Confirmer l'intérêt de Macenko** en comparant le modèle final à celui de T24 sur les mêmes patchs, avec l'intervalle de confiance de l'écart (méthode de T29).
- **Vérifier la stabilité et la calibration** du modèle final : plusieurs entraînements avec des graines différentes (T27), et une calibration comme dans T30.
- **Faire vérifier les cas ratés par un pathologiste**, pour distinguer les vraies erreurs du modèle des labels discutables.
- **Suivre les performances dans le temps**, par exemple après un changement de scanner ou de protocole de coloration.
- **Respecter le cadre réglementaire :** un logiciel d'aide au diagnostic est un dispositif médical, soumis au marquage CE (règlement (UE) 2017/745). L'AI Act (règlement (UE) 2024/1689) le classe parmi les systèmes à haut risque, qui doivent notamment prévoir une supervision humaine et une documentation claire.
- **Documenter l'outil :** usage prévu, données d'entraînement, performances par hôpital et par lame, taux de fausses alertes, limites et mises en garde.

---

## Sources

- Bansal G. et al. (2021). Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance. *CHI '21*.
- Koh P. W. et al. (2021). WILDS: A Benchmark of in-the-Wild Distribution Shifts. *ICML*.
- Macenko M. et al. (2009). A method for normalizing histology slides for quantitative analysis. *IEEE ISBI*.
- Ribeiro M. T. et al. (2016). "Why Should I Trust You?": Explaining the Predictions of Any Classifier. *KDD* (LIME).
- Selvaraju R. R. et al. (2017). Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization. *ICCV*.
- Règlement (UE) 2017/745 relatif aux dispositifs médicaux.
- Règlement (UE) 2024/1689 établissant des règles harmonisées concernant l'intelligence artificielle (AI Act).
- Tickets internes : T10, T12, T13, T14, T15, T19, T20, T22, T24, T27, T29, T30, T31, T32, T32.2, T33, T34, T35, T36.
