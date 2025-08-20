import random
from typing import Tuple
from clinical_shifteval.data import Dataset


def f(relevant_labels):
    """
    A decision function that returns True if any label in hidden_attrs is in the relevant labels set.

    Args:
        relevant_labels (set): A set of relevant labels.

    Returns:
        function: A function that checks if any label in hidden_attrs is in the relevant labels set.
    """
    def decision_function(hidden_attrs):
        return any(attr in relevant_labels for attr in hidden_attrs)
    return decision_function


def simulate_task_definition_evolution(
    dataset: Dataset,
    gamma_1: float,
    gamma_2: float,
    theta: float = 0.5,
    B_size: float = 0.5
) -> Tuple[Dataset, Dataset, set, set]:
    """
    Simulates task definition evolution by changing the decision criteria (relevant attributes)
    used to assign labels, while keeping the input data and hidden attributes fixed.

    Task definition evolution models changes in clinical priorities or criteria that redefine 
    what constitutes a positive case, while keeping the input distribution and label set constant.
    
    The decision functions f_A and f_B assign binary labels based on the presence of subsets of 
    hidden attributes: f(z) = ∨_{z_i ∈ S} z_i, where S ⊆ Z is the set of relevant attributes.

    Args:
        dataset (Dataset): The original dataset.
        theta (float): Proportion of all possible attributes considered relevant in period A (0 to 1).
        gamma_1 (float): Probability that an attribute not relevant in period A becomes newly 
                       relevant in period B (0 to 1).
        gamma_2 (float): Probability that an attribute relevant in period A loses relevance 
                       in period B (0 to 1).
        B_size (float): Proportion of the dataset to include in the B set.

    Returns:
        Tuple[Dataset, Dataset, set, set]: Modified A and B datasets, and the relevant attribute sets for A and B.
    """
    A_subset_size = int((1 - B_size) * len(dataset))
    A_subset = dataset[:A_subset_size]
    B_subset = dataset[A_subset_size:]

    all_hidden_labels = list(dataset.hidden_labels)
    num_relevant_A = int(theta * len(all_hidden_labels))
    S_A = set(random.sample(all_hidden_labels, num_relevant_A))

    # For each attribute in all_hidden_labels, determine relevance in period B
    # based on gamma_1 and gamma_2 parameters
    S_B = set()
    for label in all_hidden_labels:
        if label in S_A:
            # Attribute was relevant in period A
            # Loses relevance with probability gamma_2
            if random.random() > gamma_2:
                S_B.add(label)
        else:
            # Attribute was not relevant in period A
            # Becomes newly relevant with probability gamma_1
            if random.random() < gamma_1:
                S_B.add(label)

    f_A = f(S_A)
    f_B = f(S_B)

    for instance in A_subset:
        instance.label = f_A(instance.hidden_labels)
    for instance in B_subset:
        instance.label = f_B(instance.hidden_labels)

    return Dataset(A_subset), Dataset(B_subset), S_A, S_B
