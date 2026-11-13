"""Transformations d'augmentation pour le ticket T18."""

from torchvision import transforms

from src.config import IMAGE_SIZE, IMAGENET_MEAN, IMAGENET_STD


def get_augmentation_transform():
    """Retourne les augmentations appliquées uniquement aux images de train.

    Les rotations sont limitées aux multiples de 90 degrés pour préserver
    l'orientation carrée des patchs histologiques.
    """
    rotations = transforms.RandomChoice(
        [
            transforms.RandomRotation((0, 0)),
            transforms.RandomRotation((90, 90)),
            transforms.RandomRotation((180, 180)),
            transforms.RandomRotation((270, 270)),
        ]
    )

    return transforms.Compose(
        [
            rotations,
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomVerticalFlip(p=0.5),
            transforms.ColorJitter(
                brightness=0.15,
                contrast=0.15,
                saturation=0.15,
                hue=0.02,
            ),
        ]
    )


def get_train_transform(image_size: int = IMAGE_SIZE):
    """Augmentations puis prétraitement pour le groupe train."""
    return transforms.Compose(
        [
            get_augmentation_transform(),
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
        ]
    )


def get_eval_transform(image_size: int = IMAGE_SIZE):
    """Prétraitement déterministe pour validation et test."""
    return transforms.Compose(
        [
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
        ]
    )
