from pathlib import Path
import os


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_ROOT = Path(
    os.getenv("CAMELYON_DATA_DIR", Path.home() / "camelyon_data")
).expanduser().resolve()

CAMELYON_DIR = DATA_ROOT / "camelyon17_v1.0"
METADATA_PATH = CAMELYON_DIR / "metadata.csv"
MODELS_DIR = DATA_ROOT / "modeles"
PREDICTIONS_DIR = DATA_ROOT / "predictions"

NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"

IMAGE_SIZE = 224
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]


def check_data():
    """Vérifie que les données CAMELYON17 sont disponibles."""

    if not CAMELYON_DIR.exists():
        print(f"Dataset introuvable : {CAMELYON_DIR}")
        return False

    if not METADATA_PATH.exists():
        print(f"metadata.csv introuvable : {METADATA_PATH}")
        return False

    print(f"CAMELYON17 trouvé : {CAMELYON_DIR}")
    return True


if __name__ == "__main__":
    print("Projet :", PROJECT_ROOT)
    print("Données :", DATA_ROOT)
    check_data()
