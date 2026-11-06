import torch
from src.data import create_dataloaders

loaders = create_dataloaders(batch_size=40)

for name, loader in loaders.items():
    images, labels, metadata = next(iter(loader))

    print(name, images.shape, labels.shape)
    assert torch.isfinite(images).all()
    assert set(labels.unique().tolist()).issubset({0, 1})

print("Tous les DataLoaders fonctionnent !")


"""commande de test dans le terminal : python -m src.test_data"""