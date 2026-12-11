# secom-yield-prediction

Pass/fail prediction on real semiconductor manufacturing process data (UCI SECOM), with a focus on imbalanced classification and on explaining which process signals are linked to failures.

> **Status:** work in progress (started December 2026). Sections marked `[ ]` are filled in as the project advances.

## 1. Problem
In semiconductor manufacturing, hundreds of sensor and measurement signals are recorded for every production unit. Only a small share of units fail, and finding them early saves cost and helps trace the root cause in the process.

**Goal:** train a classifier that predicts whether a unit will **fail** from its process signals, with a high **recall on fails**. A defective unit that passes costs more than a false alarm.

## 2. Data and license
- **Dataset:** SECOM, UCI Machine Learning Repository, id 179: <https://archive.ics.uci.edu/dataset/179/secom>
- **Authors:** Michael McCann, Adrian Johnston (2008). DOI: [10.24432/C54305](https://doi.org/10.24432/C54305)
- **Size:** 1,567 samples. The file has 590 numeric sensor/process signals (`Attribute 1`–`Attribute 590`), plus a `timestamp` and the `class` label. The UCI page describes the data as "1567 x 591". Production dates run from 19/07/2008 to 17/10/2008.
- **Missing values:** 41,951 empty cells. UCI metadata says "no missing values", but the file does contain them.
- **Target (`class`):** −1 = pass, 1 = fail. 1,463 pass and 104 fail (6.64%): **strongly imbalanced**.
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0).
- The data is **not stored in this repository**. Download it with `scripts/download_data.py`, see "How to run".

*Figures checked on 11-12-2026 against the UCI API metadata and the file `data.csv` downloaded from UCI.*

## 3. Method
Planned steps, updated as they are completed:
- [ ] **EDA:** missing values per column, constant columns, distributions, correlations, class balance
- [ ] **Preprocessing pipeline (scikit-learn):** imputation, removal of near-constant features, scaling, feature selection
- [ ] **Models:** logistic regression, random forest, gradient boosting
- [ ] **Imbalance:** class weights and decision-threshold choice
- [ ] **Validation:** stratified cross-validation, hyperparameter search
- [ ] **Metrics:** recall on fails, precision, PR-AUC, confusion matrix (accuracy alone is misleading at 6.6% fails)
- [ ] **Interpretability:** permutation importance, then SHAP
- [ ] **Neural network:** a small MLP in PyTorch, compared with the best scikit-learn model

## 4. Results
[ Table: model | recall (fail) | precision (fail) | PR-AUC | notes ]

[ Confusion matrix of the chosen model and chosen threshold ]

[ Top features and what they suggest ]

## 5. Limitations
[ e.g. small number of fails, anonymised features with no physical meaning, no information on the process step, results on a public dataset that may not transfer to other fabs ]

## 6. How to run
```bash
git clone https://github.com/toppolano/secom-yield-prediction.git
cd secom-yield-prediction
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_data.py    # saves data/secom.csv
```
Then open the notebooks in `notebooks/` in order: [ list the notebooks ]

## 7. What I learned
[ 3–5 points, e.g. why accuracy misleads on imbalanced data, how threshold choice changes recall and precision… ]

Daily notes are in [`IMPARATO.md`](IMPARATO.md), in Italian.

## Project structure
```
data/            downloaded data (not tracked by git)
notebooks/       EDA and experiments
src/             reusable code (pipeline, evaluation)
scripts/         utility scripts (data download)
reports/figures/ charts used in this README
tests/           tests
```

## Author
Domenico Milone – ITS "Data Manager" student, Catania · [GitHub](https://github.com/toppolano)

Code released under the MIT License. Data © the original authors, CC BY 4.0.
