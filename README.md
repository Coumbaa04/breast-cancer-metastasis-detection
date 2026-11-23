# breast-cancer-metastasis-detection

Projet de détection de métastases du cancer du sein sur des patchs
CAMELYON17-WILDS. Les notebooks sont organisés par ticket et les fichiers
volumineux (données, poids et prédictions) restent en dehors de Git.

## Installation

Depuis la racine du dépôt :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Lancer ensuite Jupyter depuis la racine du projet afin que les imports `src`
et les chemins relatifs soient correctement résolus :

```bash
jupyter lab
```

Une version récente de Python est recommandée. PyTorch peut nécessiter une
installation adaptée au système et au matériel disponible ; vérifier la
version compatible avec son environnement (CPU, CUDA ou Apple Silicon).

## Données CAMELYON17

Le chemin attendu par défaut est :

```text
~/camelyon_data/camelyon17_v1.0/
```

Le dossier doit notamment contenir `metadata.csv` et les fichiers du dataset
CAMELYON17-WILDS. Le notebook `T09_telechargement_wilds.ipynb` prépare ce
dataset. Les données ne doivent pas être copiées dans le dépôt.

Pour utiliser un autre emplacement, définir `CAMELYON_DATA_DIR` avant de
lancer Python ou Jupyter :

```bash
export CAMELYON_DATA_DIR=/chemin/vers/camelyon_data
```

Le code centralise ensuite les chemins dans `src/config.py` :

```text
$CAMELYON_DATA_DIR/modeles/       checkpoints et poids entraînés
$CAMELYON_DATA_DIR/predictions/   CSV de scores et prédictions
reports/figures/                  figures conservées dans le dépôt
reports/                          tableaux et synthèses exportés
```

Les dossiers `modeles/`, `predictions/`, `checkpoints/`, ainsi que les
fichiers de poids `*.pt`, `*.pth` et `*.ckpt`, sont exclus de Git.

## Checkpoints nécessaires

Les notebooks d’évaluation et d’interprétabilité ne réentraînent pas les
modèles. Les checkpoints doivent être placés manuellement dans :

```text
~/camelyon_data/modeles/T22_petit_cnn.pt
~/camelyon_data/modeles/T23_resnet_A.pt
~/camelyon_data/modeles/T24_resnet_B.pt
```

T23 produit `T23_resnet_A.pt`. T24 repart de ce checkpoint et produit
`T24_resnet_B.pt`. Les poids T23/T24 doivent donc être récupérés depuis la
branche ou l’espace de travail où ils ont été entraînés, puis copiés dans ce
dossier local ; ils ne doivent pas être commités.

## Ordre d’exécution recommandé

Les notebooks d’exploration peuvent être exécutés séparément après T09. Pour
reproduire le parcours principal, utiliser cet ordre :

1. `T09_telechargement_wilds.ipynb` — téléchargement/préparation des données.
2. `T17_dataloader-pretraitement.ipynb` puis `T18_augmentation_donnees.ipynb` — validation du chargement et des augmentations.
3. `T22_cnn_from_scratch.ipynb` — modèle CNN de référence et checkpoint T22.
4. `T23_resnet18_extraction_caracteristiques_A.ipynb` — ResNet A et checkpoint T23.
5. `T24_resnet18_fine_tuning_B.ipynb` — fine-tuning et checkpoint T24.
6. `T28_evaluation_patch.ipynb` — évaluation patch et CSV de prédictions.
7. `T29_intervalles_confiance.ipynb` et `T30_calibration.ipynb` — incertitude et calibration.
8. `T31_domain_shift_validation_test.ipynb`, `T32_ablation_coloration.ipynb` et `T33_agregation_lame_pn.ipynb` — analyses complémentaires.
9. `T34_gradcam.ipynb`, `T35_seconde_methode_interpretabilite.ipynb` et `T36_analyse_faux_negatifs.ipynb` — interprétabilité et erreurs.

Les tickets T10 à T16, T19 à T21 et T25 sont des analyses complémentaires.
Ils nécessitent les données et, selon le notebook, un checkpoint déjà produit.
Les cellules de prérequis présentes au début des notebooks doivent être
consultées avant exécution.

Les notebooks T22, T23, T24, T25 et T32 peuvent nécessiter plusieurs heures
et/ou un GPU. Les notebooks d’évaluation, de calibration et d’interprétabilité
réutilisent les checkpoints et sont beaucoup moins coûteux, mais leur durée
dépend du nombre de patchs évalués.

## Tests et vérifications

Après installation des dépendances, depuis la racine du dépôt :

```bash
python -m pytest -q src/test_evaluation.py
python -m src.test_data
python -m src.config
```

Le premier test vérifie la reproductibilité des sous-échantillons et les
métriques. Le second charge un batch pour les méthodes A et B du DataLoader.
Le dernier vérifie la présence de `metadata.csv` et affiche les chemins
utilisés. Ces commandes ne lancent aucun entraînement.

## Sorties générées

Les expériences créent notamment :

- des checkpoints dans `~/camelyon_data/modeles/` (`T22_petit_cnn.pt`,
  `T23_resnet_A.pt`, `T24_resnet_B.pt`) ;
- des prédictions CSV dans `~/camelyon_data/predictions/`, notamment les
  sorties T22, T23/T24 et `T28_val_1500.csv`/`T28_test_1500.csv` ;
- des figures dans `reports/figures/` pour les courbes T23/T24, la calibration
  T30 et les cartes Grad-CAM T34 ;
- des tableaux d’analyse dans `reports/`, notamment
  `T34_gradcam_exemples.csv`.

Le suivi lisible des expériences est disponible dans
[`docs/experiences.md`](docs/experiences.md), avec une version CSV pour un
tableur. Les résultats scientifiques existants ne doivent pas être régénérés
uniquement pour installer ou tester le projet.

## Visualiser le suivi des expériences — T26

Le registre lisible directement dans le dépôt est disponible dans
[`docs/experiences.md`](docs/experiences.md). Une version tabulaire importable
dans Excel, LibreOffice ou Google Sheets est disponible dans
[`docs/experiences.csv`](docs/experiences.csv).

Le fichier [`docs/experiences.xlsx`](docs/experiences.xlsx) est conservé comme
sortie historique du générateur, mais le Markdown et le CSV sont les formats de
référence pour consulter le suivi sans extension VS Code.

Pour l'ouvrir directement dans VS Code, installez l'extension recommandée **OpenXML Viewer** :

```bash
code --install-extension tmidorikawa.openxml-viewer
```

Ou ouvrez le projet dans VS Code : une recommandation d'installation apparaîtra automatiquement dans l'onglet Extensions.

Après installation, faites un clic droit sur `docs/experiences.xlsx`, choisissez **Open With...**, puis **OpenXML Viewer**.

## Utiliser le DataLoader — ticket T17

Le fichier `src/data.py` fournit la fonction `create_dataloaders()`. Elle prépare les images CAMELYON17-WILDS pour PyTorch : augmentations T18 optionnelles sur `train`, redimensionnement en `224 x 224`, conversion en tenseurs et normalisation ImageNet.

### 1. Préparer l’environnement

Depuis la racine du projet :

```bash
source .venv/bin/activate
```

Les données doivent être disponibles dans :

```text
~/camelyon_data/camelyon17_v1.0
```

### 2. Utilisation par défaut — méthode B

La méthode par défaut utilise un `WeightedRandomSampler` qui donne un poids similaire à chaque lame du groupe `train`.

```python
from src.data import create_dataloaders

loaders = create_dataloaders(batch_size=40)

train_loader = loaders["train"]
val_loader = loaders["val"]
test_loader = loaders["test"]
```

Les groupes disponibles sont :

```python
loaders["train"]   # entraînement, sampler par lame + augmentations par défaut
loaders["id_val"]   # validation dans les hôpitaux connus
loaders["val"]      # validation WILDS, nouvel hôpital
loaders["test"]     # test final
```

Le sampler et les augmentations sont utilisés uniquement pour `train`. Les groupes de validation et de test ne sont ni rééquilibrés, ni mélangés, ni augmentés.

### 3. Utiliser la méthode A — shuffle classique

Pour désactiver le rééquilibrage et utiliser un mélange classique :

```python
loaders_A = create_dataloaders(
    batch_size=40,
    balance_train=False,
)
```

Avec `balance_train=False`, le train utilise un `RandomSampler` standard.

### 4. Reproduire exactement le prétraitement T17

Pour désactiver les augmentations T18 tout en gardant le sampler par lame T17 :

```python
loaders_T17 = create_dataloaders(
    batch_size=40,
    balance_train=True,
    augment_train=False,
)
```

Pour obtenir le T17 complet sans sampler ni augmentation :

```python
loaders_T17_standard = create_dataloaders(
    batch_size=40,
    balance_train=False,
    augment_train=False,
)
```

### 5. Vérifier un batch

```python
images, labels, metadata = next(iter(loaders["train"]))

print(images.shape)   # torch.Size([40, 3, 224, 224])
print(labels.shape)   # torch.Size([40])
print(metadata.shape) # torch.Size([40, 4])
```

### 6. Tester les deux méthodes

Le script suivant teste A et B :

```bash
python -m src.test_data
```

Il vérifie les dimensions des images, les labels `0/1` et le type de sampler utilisé.

### Important

- La méthode B par lame et les augmentations T18 sont les comportements par défaut actuels sur `train`.
- La méthode C « classe + lame » est étudiée dans `notebooks/T17_dataloader-pretraitement.ipynb`, mais n’est pas intégrée à `src/data.py`.
- Les données et les splits officiels WILDS ne sont jamais modifiés.
