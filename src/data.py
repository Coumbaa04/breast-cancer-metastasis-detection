from pathlib import Path

import torch
from torch.utils.data import DataLoader, WeightedRandomSampler
from torchvision import transforms
from wilds.datasets.camelyon17_dataset import Camelyon17Dataset

from src.config import DATA_ROOT

IMAGE_SIZE = 224
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]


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


def create_datasets(data_root: Path = DATA_ROOT):
    """Crée les groupes officiels CAMELYON17-WILDS."""
    dataset = Camelyon17Dataset(
        version="1.0",
        root_dir=str(data_root),
        download=False,
    )

    transform = get_transform()

    return {  # Groupes officiels de WILDS
        "train": dataset.get_subset("train", transform=transform),
        "id_val": dataset.get_subset("id_val", transform=transform),
        "val": dataset.get_subset("val", transform=transform),
        "test": dataset.get_subset("test", transform=transform),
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
):
    """Crée les DataLoaders, avec équilibrage des lames sur train uniquement."""
    datasets = create_datasets()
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

