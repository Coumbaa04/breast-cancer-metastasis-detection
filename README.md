# breast-cancer-metastasis-detection

Projet de détection de métastases du cancer du sein sur des patchs
CAMELYON17-WILDS. Les notebooks sont organisés par ticket. Les données, les
checkpoints et les prédictions volumineuses restent en dehors de Git.

## Installation et données

Depuis la racine du dépôt :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter lab
```

Le chemin de données attendu par défaut est :

```text
~/camelyon_data/camelyon17_v1.0/
```

Le dataset CAMELYON17-WILDS peut être préparé avec
`notebooks/T09_telechargement_wilds.ipynb`. Pour utiliser un autre emplacement,
définir `CAMELYON_DATA_DIR` avant de lancer Python ou Jupyter :

```bash
export CAMELYON_DATA_DIR=/chemin/vers/camelyon_data
```

Les chemins sont centralisés dans `src/config.py` :

```text
$CAMELYON_DATA_DIR/modeles/       checkpoints et poids
$CAMELYON_DATA_DIR/predictions/   scores et prédictions CSV
reports/figures/                  figures du projet
reports/                          tableaux et synthèses
```

Les datasets, checkpoints et fichiers `*.pt`, `*.pth`, `*.ckpt` ne doivent pas
être ajoutés à Git.

## Checkpoints et modèle final

T23 produit `T23_resnet_A.pt` et T24 produit `T24_resnet_B.pt`. Le pipeline
final retenu dans T32.2 produit :

```text
~/camelyon_data/modeles/T32_2_resnet_macenko.pt
```

T32.2 reprend le ResNet18 fine-tuné de T24 et ajoute la normalisation Macenko,
le filtre des patchs contenant plus de 60 % de pixels vides, les augmentations
géométriques sans augmentation de couleur et une cible de rappel de 95 %. Le
checkpoint reste volontairement hors Git.

Les scores T24 et T32.2 ne sont pas directement comparables : T32.2 utilise un
filtre, un seuil et un ensemble de patchs différents. T24 reste la référence
historique ; T32.2 est le pipeline final retenu par l’équipe.

## Ordre d'exécution recommandé

1. T09 : téléchargement et préparation des données.
2. T10 à T16 : exploration, qualité, couleurs, fuites et labels pN.
3. T17 puis T18 : DataLoader, prétraitement et augmentations.
4. T19 puis T20 : Macenko et déséquilibre réaliste.
5. T21 à T25 : modèles de référence, CNN, ResNet18 et comparaison d’architectures.
6. T28 à T31 : évaluation patch, intervalles, calibration et domain shift.
7. T32 : ablation des traitements de couleur sur le petit CNN.
8. T33 à T36 : agrégation pN, Grad-CAM, LIME et analyse des faux négatifs.
9. T32.2 : entraînement et évaluation du pipeline final ResNet18 + Macenko.

T22, T23, T24, T25, T32 et T32.2 peuvent nécessiter plusieurs heures et/ou un
GPU. T32.2 ne doit pas être relancé uniquement pour consulter ses résultats si
le checkpoint externe et ses sorties sont déjà disponibles.

## Tests

Depuis la racine du dépôt et après installation :

```bash
python -m pytest -q src/test_evaluation.py
python -m src.test_data
python -m src.config
```

Ces commandes vérifient les métriques, le DataLoader et la présence des données.
Elles ne lancent aucun entraînement.

## Sorties principales

- `~/camelyon_data/modeles/` : checkpoints T22, T23, T24 et T32.2 ;
- `~/camelyon_data/predictions/` : scores CSV de T22 à T30 ;
- `reports/figures/` : courbes, calibration, Grad-CAM et comparaison LIME ;
- `reports/T34_gradcam_exemples.csv` : exemples sélectionnés pour T34 ;
- `docs/experiences.md` et `docs/experiences.csv` : registre lisible des expériences.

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
