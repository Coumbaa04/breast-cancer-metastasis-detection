# breast-cancer-metastasis-detection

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
