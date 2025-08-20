import json
from typing import List, Dict, Set
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Instance:
    """
    A class to represent a single instance of data.
    
    Attributes:
        text (str): The text of the instance.
        label (str, optional): The label of the instance.
        hidden_labels (Set[str], optional): A set of hidden labels for the instance.
    """
    text: str
    label: str = None
    hidden_labels: Set[str] = None


class Dataset:
    """
    A class to represent a dataset of instances.
    
    Attributes:
        instances (List[Instance]): A list of instances in the dataset.
        labels (Set[str], optional): A set of unique labels in the dataset.
        hidden_labels (Set[str], optional): A set of unique hidden labels in the dataset.
    """
    instances: List[Instance]

    def __init__(self, instances: List[Instance]):
        """
        Initializes the Dataset with a list of instances.

        Args:
            instances (List[Instance]): A list of instances to initialize the dataset with.
        """
        self.instances = instances
        self.labels: Set[str] = set()
        self.hidden_labels: Set[str] = set()
        for instance in instances:
            if instance.label is not None:
                self.labels.add(str(instance.label))
            if instance.hidden_labels is not None:
                self.hidden_labels.update(instance.hidden_labels)

    def __len__(self):
        return len(self.instances)

    def __getitem__(self, idx):
        return self.instances[idx]

    def __repr__(self):
        return repr(self.instances)
    
    @classmethod
    def from_jsonl(cls, file_path: str, limit=None):
        """
        Reads a JSONL file and creates a Dataset instance.

        Args:
            file_path (str): The path to the JSONL file.
            limit (int, optional): The maximum number of lines to read. Defaults to None.
        
        Returns:
            Dataset: A new Dataset instance populated with data from the JSONL file.
        """
        instances = []
        with open(file_path, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if limit is not None and i >= limit:
                    break
                data = json.loads(line)
                text = data.get('text', '')
                label = data.get('label', None)
                if data.get('hidden_labels') is not None:
                    hidden_labels_set = set(data['hidden_labels'])
                else:
                    hidden_labels_set = None
                instance = Instance(text=text, label=label, hidden_labels=hidden_labels_set)
                instances.append(instance)
        return cls(instances)