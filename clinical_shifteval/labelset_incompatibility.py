import random
from typing import Tuple
from clinical_shifteval.data import Dataset


def simulate_labelset_incompatibility(dataset: Dataset, alpha: float, beta: float, B_size: float = 0.5, shuffle: bool = True) -> Tuple[Dataset, Dataset]:
    """
    Simulates label-set incompatibility by modifying the label set of a dataset.

    Args:
        dataset (Dataset): The original dataset.
        alpha (float): The A-only label ratio (proportion of labels in the A set but not in the B set).
        beta (float): The B-only label ratio (proportion of labels in the B set but not in the A set).
        B_size (float): The proportion of the dataset to include in the A/B split.
        shuffle (bool): Whether to shuffle the dataset before splitting.

    Returns:
        Tuple[Dataset, Dataset]: A tuple containing the modified A and B datasets.
    """
    A_size = int((1 - B_size) * len(dataset))
    # Extract all unique labels from the dataset
    all_labels = list(dataset.labels)
    labels_size = len(all_labels)

    # Calculate the number of test-only and train-only labels
    A_only_labels_size = int(alpha * labels_size)
    B_only_labels_size = int(beta * labels_size)

    # Randomly select test-only and train-only labels
    random.shuffle(all_labels)
    A_only_labels = set(all_labels[:A_only_labels_size])
    B_only_labels = set(
        all_labels[A_only_labels_size:A_only_labels_size + B_only_labels_size])
    shared_labels = set(
        all_labels[A_only_labels_size + B_only_labels_size:])

    # shuffle the dataset if required
    if shuffle:
        random.shuffle(dataset.instances)

    instances_per_label = {}
    for instance in dataset.instances:
        if instance.label not in instances_per_label:
            instances_per_label[instance.label] = []
        instances_per_label[instance.label].append(instance)

    B = []
    A = []

    for shared_label in shared_labels:
        if len(instances_per_label[shared_label]) < 4:
            raise ValueError(
                f"Label {shared_label} does not have enough instances to be shared between train and test sets.")
        B.append(instances_per_label[shared_label].pop(0))
        A.append(instances_per_label[shared_label].pop(0))
        instances_for_A_size = int(
            len(instances_per_label[shared_label]) * (1 - B_size))
        A.extend(
            instances_per_label[shared_label][:instances_for_A_size])
        B.extend(
            instances_per_label[shared_label][instances_for_A_size:])

    for B_only_label in B_only_labels:
        for instance in instances_per_label[B_only_label]:
            B.append(instance)

    for A_only_label in A_only_labels:
        for instance in instances_per_label[A_only_label]:
            A.append(instance)

    return Dataset(A), Dataset(B)
