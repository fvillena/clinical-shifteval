# Clinical-ShiftEval

A framework for simulating dynamic clinical NLP tasks

## Description
Clinical-ShiftEval provides tools to evaluate how clinical language models perform under distribution shifts and evolving task definitions in medical contexts. The library helps researchers and practitioners assess model robustness when faced with changes in clinical terminology, diagnostic criteria, or specialty-specific variations.

## Installation
You can install the package directly from GitHub:

```bash
pip install git+https://github.com/fvillena/clinical-shifteval.git
```

## Features

- Label Set Incompatibility: Tools to evaluate models when label sets change between training and testing
- Task Definition Evolution: Analysis for model performance when task definitions change over time

## Usage

Example usage with the specialties dataset:

```python
from clinical_shifteval.data import Dataset
from clinical_shifteval.labelset_incompatibility import simulate_labelset_incompatibility

# Load specialty data
specialties = Dataset.from_jsonl("/workspaces/clinical-shifteval/data/specialties.jsonl")

# Simulate label set incompatibility
A, B = simulate_labelset_incompatibility(
    specialties,
    alpha=0.1,
    beta=0.1,
)
```
## Examples

See the notebooks directory for detailed examples.