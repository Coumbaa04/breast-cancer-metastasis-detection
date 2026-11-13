# breast-cancer-metastasis-detection

## Utiliser le DataLoader — ticket T17

Le fichier `src/data.py` fournit la fonction `create_dataloaders()`. Elle prépare les images CAMELYON17-WILDS pour PyTorch : redimensionnement en `224 x 224`, conversion en tenseurs et normalisation ImageNet.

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
loaders["train"]   # entraînement, sampler par lame par défaut
loaders["id_val"]   # validation dans les hôpitaux connus
loaders["val"]      # validation WILDS, nouvel hôpital
loaders["test"]     # test final
```

Le sampler est utilisé uniquement pour `train`. Les groupes de validation et de test ne sont ni rééquilibrés ni mélangés.

### 3. Utiliser la méthode A — shuffle classique

Pour désactiver le rééquilibrage et utiliser un mélange classique :

```python
loaders_A = create_dataloaders(
    batch_size=40,
    balance_train=False,
)
```

Avec `balance_train=False`, le train utilise un `RandomSampler` standard.

### 4. Vérifier un batch

```python
images, labels, metadata = next(iter(loaders["train"]))

print(images.shape)   # torch.Size([40, 3, 224, 224])
print(labels.shape)   # torch.Size([40])
print(metadata.shape) # torch.Size([40, 4])
```

### 5. Tester les deux méthodes

Le script suivant teste A et B :

```bash
python -m src.test_data
```

Il vérifie les dimensions des images, les labels `0/1` et le type de sampler utilisé.

### Important

- La méthode B par lame est la méthode par défaut actuelle.
- La méthode C « classe + lame » est étudiée dans `notebooks/T17-dataloader-pretraitement.ipynb`, mais n’est pas encore intégrée à `src/data.py`.
- Les données et les splits officiels WILDS ne sont jamais modifiés.
