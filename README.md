# Melon Root Rot Prediction

A machine learning project for classifying melon root rot risk from soil measurements.

## What is included

This public repository contains:

- Data cleaning script in `preprocessing/cleaning.py`
- Training and evaluation notebooks in `notebooks/`
- Interactive prediction notebook in `notebooks/prediction_demo.ipynb`
- Python dependencies in `requirements.txt`

The dataset and trained model are not included because the dataset is a private PBL project resource.

## Features and risk classes
The model uses:

- `pH`
- `EC`
- `Humidity`

Risk classes:

- `Safe`
- `Low`
- `Medium`
- `High`
- `Very High`

## Local project files

To run the notebooks, place the private files locally using this structure:

```text
melon_root/
├── data/
│   ├── raw/
│   ├── processed/
│   └── dataset/
│       └── Melon Root Rot Dataset.xlsx
└── models/
    └── final_model_melon_root.pkl
```

These folders are excluded from the public repository by `.gitignore`.

## Setup

Clone the repository and enter the project folder:

```bash
git clone git@github.com:rakhaaswangga/melon_root_rot_prediction.git
cd melon_root_rot_prediction
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Open the project in VS Code and select the `.venv` Python kernel.

## Notebook workflow

Run the notebooks in this order:

1. `root_prediction.ipynb` — Random Forest baseline.
2. `model_comparison.ipynb` — comparison of Logistic Regression, SVM, ANN/MLP, and Random Forest.
3. `final_eval.ipynb` — trains the final Random Forest on the full Training Set and evaluates it on the Testing Set.
4. `prediction_demo.ipynb` — predicts a risk level from user-entered `pH`, `EC`, and `Humidity` values.

The `final_eval.ipynb` notebook creates the local model file:

```text
models/final_model_melon_root.pkl
```

The `prediction_demo.ipynb` notebook requires this local model file.

## Model comparison result

Models were compared using 5-fold stratified cross-validation. Macro F1 was used as the main metric because the classes are imbalanced.

| Model | Mean Accuracy | Mean Macro F1 |
|---|---:|---:|
| Random Forest | 0.9583 | 0.9714 |
| ANN/MLP | 0.8796 | 0.8723 |
| SVM | 0.8157 | 0.7926 |
| Logistic Regression | 0.4370 | 0.3754 |

Random Forest was selected as the final model. On the separate Testing Set, it achieved an accuracy of 0.9556 and a Macro F1 score of 0.9679.

## Scope and limitation

The model predicts the risk level at the time of measurement using current `pH`, `EC`, and `Humidity` values. It does not predict the risk three days ahead. Three-day forecasting would require timestamped historical measurements and future risk labels.

The reported scores describe performance on the current dataset. Results on new field data may be different.
