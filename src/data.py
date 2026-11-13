from pathlib import Path

import torch
from torch.utils.data import DataLoader, WeightedRandomSampler
from torchvision import transforms
from wilds.datasets.camelyon17_dataset import Camelyon17Dataset

from src.augment import get_eval_transform, get_train_transform
from src.config import (
    DATA_ROOT,
    IMAGE_SIZE,
    IMAGENET_MEAN,
    IMAGENET_STD,
)


def get_transform():
    """Prétraitement commun aux images."""
    return transforms.Compose(
        [
            transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),  # Images en 224 x 224
            transforms.ToTensor(),  # Pixels convertis entre 0 et 1
            transforms.Normalize(  # Normalisation ImageNet
                mean=IMAGENET_MEAN,
                std=IMAGENET_STD,
            ),
        ]
    )


def create_datasets(data_root: Path = DATA_ROOT, augment_train: bool = True):
    """Crée les groupes WILDS avec ou sans augmentation de train.

    Args:
        data_root: dossier racine contenant CAMELYON17-WILDS.
        augment_train: applique T18 à train si True. Si False, reproduit
            le prétraitement T17 sans augmentation aléatoire.
    """
    dataset = Camelyon17Dataset(
        version="1.0",
        root_dir=str(data_root),
        download=False,
    )

    train_transform = get_train_transform() if augment_train else get_eval_transform()
    eval_transform = get_eval_transform()

    return {  # Groupes officiels de WILDS
        "train": dataset.get_subset("train", transform=train_transform),
        "id_val": dataset.get_subset("id_val", transform=eval_transform),
        "val": dataset.get_subset("val", transform=eval_transform),
        "test": dataset.get_subset("test", transform=eval_transform),
    }


def create_slide_sampler(dataset, subset):
    """Donne le même poids total à chaque lame du sous-ensemble."""
    metadata = dataset.metadata_array[subset.indices]

    # Les deux premières colonnes correspondent à l'hôpital et à la lame.
    slide_ids = metadata[:, :2]
    _, inverse, counts = torch.unique(
        slide_ids,
        dim=0,
        return_inverse=True,
        return_counts=True,
    )

    # Chaque patch d'une lame reçoit 1 / nombre_de_patchs_de_la_lame.
    weights = 1.0 / counts[inverse].double()

    return WeightedRandomSampler(
        weights=weights,
        num_samples=len(weights),
        replacement=True,
    )


def create_dataloaders(
    batch_size: int = 40,
    num_workers: int = 0,
    balance_train: bool = True,
    augment_train: bool = True,
):
    """Crée les DataLoaders avec les options T17 et T18.

    ``balance_train`` contrôle le sampler T17.
    ``augment_train`` contrôle les augmentations T18.
    """
    datasets = create_datasets(augment_train=augment_train)
    train_sampler = (
        create_slide_sampler(datasets["train"].dataset, datasets["train"])
        if balance_train
        else None
    )

    return {
        "train": DataLoader(
            datasets["train"],
            batch_size=batch_size,
            sampler=train_sampler,
            shuffle=train_sampler is None,
            num_workers=num_workers,
        ),
        "id_val": DataLoader(
            datasets["id_val"],
            batch_size=batch_size,
            shuffle=False,
            num_workers=num_workers,
        ),
        "val": DataLoader(
            datasets["val"],
            batch_size=batch_size,
            shuffle=False,
            num_workers=num_workers,
        ),
        "test": DataLoader(
            datasets["test"],
            batch_size=batch_size,
            shuffle=False,
            num_workers=num_workers,
        ),
    }

