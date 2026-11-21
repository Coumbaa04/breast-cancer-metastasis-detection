import numpy as np

from src.evaluation import classification_metrics, fixed_subset_indices


class DummyDataset:
    def __len__(self):
        return 10


def test_fixed_subset_is_reproducible_and_bounded():
    dataset = DummyDataset()
    first = fixed_subset_indices(dataset, n_samples=3000, seed=42)
    second = fixed_subset_indices(dataset, n_samples=3000, seed=42)

    np.testing.assert_array_equal(first, second)
    assert len(first) == len(dataset)
    assert np.all(np.diff(first) >= 0)


def test_classification_metrics_contains_common_sample_size():
    scores = np.array([0.1, 0.9, 0.8, 0.2])
    labels = np.array([0, 1, 1, 0])

    metrics = classification_metrics(scores, labels)

    assert metrics["Nombre de patchs"] == 4
    assert metrics["Rappel"] == 1.0
