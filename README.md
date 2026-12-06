# Melon Root Rot Prediction

A machine learning project for predicting the root rot risk level of melon plants based on soil conditions.

## Features

- `pH`
- `EC`
- `Humidity`

## Risk Classes

- `Safe`
- `Low`
- `Medium`
- `High`
- `Very High`

## Project Structure

```text
melon_root/
├── data/
│   ├── raw/          # Original dataset
│   ├── processed/    # Cleaned data
│   └── dataset/      # Encoded and split dataset
├── models/           # Trained models
├── notebooks/        # Analysis and training notebooks
├── preprocessing/    # Data cleaning scripts
└── README.md
```

## Environment

Activate the virtual environment:

```bash
source .venv/bin/activate
```

If the required packages are not installed:

```bash
python -m pip install pandas openpyxl scikit-learn matplotlib seaborn joblib jupyter ipykernel
```

## Notebook Workflow

1. `root_prediction.ipynb` — Random Forest baseline.
2. `model_comparison.ipynb` — comparison of several machine learning models.
3. `final_eval.ipynb` — final evaluation on the Testing Set.
4. `prediction_demo.ipynb` — interactive prediction using user input.

Run the notebooks from the project root or select this kernel:

```text
/home/khae/Documents/melon_root/.venv/bin/python
```

## Final Model

The final model uses `RandomForestClassifier` and is saved at:

```text
models/final_model_melon_root.pkl
```

The model receives `pH`, `EC`, and `Humidity` values and predicts the risk level at the time of measurement.

This model is not designed to predict risk three days ahead. Three-day forecasting requires historical timestamped data and a future risk target.

## Model Comparison Summary

Models were compared using 5-fold stratified cross-validation on the Training Set. Macro F1 was used as the main metric because the classes are imbalanced.

| Model | Mean Accuracy | Mean Macro F1 |
|---|---:|---:|
| Random Forest | 0.9583 | 0.9714 |
| ANN/MLP | 0.8796 | 0.8723 |
| SVM | 0.8157 | 0.7926 |
| Logistic Regression | 0.4370 | 0.3754 |

Random Forest was selected as the baseline and final model because it achieved the highest mean Macro F1 and remained stable across the cross-validation folds. On the separate Testing Set, it achieved an accuracy of 0.9556 and a Macro F1 score of 0.9679.

These results describe performance on the current dataset, which is based on pH, EC, and humidity conditions. Performance on new field data may be different.

## Dataset Note

The dataset is used for the PBL project and must not be redistributed without permission from its owner.
