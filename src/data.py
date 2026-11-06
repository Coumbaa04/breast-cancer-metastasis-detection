from pathlib import Path

from torch.utils.data import DataLoader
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

    return { #on reprend les groupes officiels de wilds dataset
        "train": dataset.get_subset("train", transform=transform),
        "id_val": dataset.get_subset("id_val", transform=transform),
        "val": dataset.get_subset("val", transform=transform),
        "test": dataset.get_subset("test", transform=transform),
    }


def create_dataloaders(batch_size: int = 40, num_workers: int = 0):
    """Crée les DataLoaders pour l'entraînement et l'évaluation."""
    datasets = create_datasets()

    return {
        name: DataLoader(
            subset,
            batch_size=batch_size,
            shuffle=(name == "train"), 
            num_workers=num_workers,
        )
        for name, subset in datasets.items()
    }

