"""Utilities for reproducible, comparable model evaluation."""

from pathlib import Path

import numpy as np
import torch
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from torch import nn
from torch.utils.data import DataLoader, Subset
from torchvision import models


def fixed_subset_indices(dataset, n_samples=3000, seed=42):
    """Return deterministic, sorted indices for a shared evaluation subset."""
    n_samples = min(n_samples, len(dataset))
    rng = np.random.default_rng(seed)
    return np.sort(rng.choice(len(dataset), size=n_samples, replace=False))


def make_subset_loader(dataset, indices, batch_size=64, num_workers=0):
    """Build a deterministic loader from already selected dataset indices."""
    return DataLoader(
        Subset(dataset, indices),
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
    )


def load_resnet18_feature_extractor(checkpoint_path, device):
    """Load the T23 frozen ResNet18 backbone and trained classifier."""
    checkpoint_path = Path(checkpoint_path)
    if not checkpoint_path.exists():
        raise FileNotFoundError(
            f"Checkpoint ResNet18 introuvable : {checkpoint_path}. "
            "Exécutez d'abord le notebook T23."
        )

    resnet = models.resnet18(weights=None)
    n_features = resnet.fc.in_features
    backbone = nn.Sequential(*list(resnet.children())[:-1]).to(device)
    classifier = nn.Linear(n_features, 2).to(device)
    checkpoint = torch.load(checkpoint_path, map_location=device)

    missing_backbone, unexpected_backbone = backbone.load_state_dict(
        checkpoint["backbone"]
    )
    missing_classifier, unexpected_classifier = classifier.load_state_dict(
        checkpoint["classifieur"]
    )
    if missing_backbone or unexpected_backbone or missing_classifier or unexpected_classifier:
        raise ValueError("Checkpoint ResNet18 incompatible avec l'architecture T23.")

    backbone.eval()
    classifier.eval()
    return backbone, classifier


@torch.no_grad()
def predict_resnet18(backbone, classifier, loader, device):
    """Return positive-class scores and labels for a ResNet18 loader."""
    scores, labels = [], []
    for images, batch_labels, _ in loader:
        features = torch.flatten(backbone(images.to(device)), 1)
        logits = classifier(features)
        scores.append(torch.softmax(logits, dim=1)[:, 1].cpu().numpy())
        labels.append(batch_labels.numpy())
    return np.concatenate(scores), np.concatenate(labels)


def classification_metrics(scores, labels, threshold=0.5):
    """Compute the metrics used by T23/T25 from scores and binary labels."""
    predictions = (scores >= threshold).astype(int)
    return {
        "Accuracy": accuracy_score(labels, predictions),
        "Précision": precision_score(labels, predictions, zero_division=0),
        "Rappel": recall_score(labels, predictions, zero_division=0),
        "F1-score": f1_score(labels, predictions, zero_division=0),
        "PR-AUC": average_precision_score(labels, scores),
        "ROC-AUC": roc_auc_score(labels, scores),
        "Nombre de patchs": len(labels),
    }
