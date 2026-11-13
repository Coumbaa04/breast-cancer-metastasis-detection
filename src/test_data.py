import torch
from torch.utils.data import RandomSampler, WeightedRandomSampler

from src.data import create_dataloaders


def test_method(name, loaders, expected_sampler):
    """Vérifie une méthode de chargement sur les quatre groupes."""
    train_sampler = loaders["train"].sampler
    print(f"\nMéthode {name} : {type(train_sampler).__name__}")
    assert isinstance(train_sampler, expected_sampler)

    for split_name, loader in loaders.items():
        images, labels, metadata = next(iter(loader))

        print(f"{split_name} :", images.shape, labels.shape)
        assert images.shape == (40, 3, 224, 224)
        assert labels.shape == (40,)
        assert torch.isfinite(images).all()
        assert set(labels.unique().tolist()).issubset({0, 1})


# A — shuffle classique, sans rééquilibrage.
loaders_A = create_dataloaders(batch_size=40, balance_train=False)
test_method("A — standard", loaders_A, RandomSampler)

# B — WeightedRandomSampler équilibré par lame.
loaders_B = create_dataloaders(batch_size=40, balance_train=True)
test_method("B — par lame", loaders_B, WeightedRandomSampler)

print("\nLes méthodes A et B fonctionnent !")
