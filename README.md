# Flood Risk Prediction Using Machine Learning

## Overview

This project predicts flood risk using Machine Learning techniques and environmental indicators. The model analyzes multiple factors such as rainfall intensity, urbanization, climate change, river management, and deforestation to determine the probability of flooding.

The project uses Logistic Regression for binary classification and achieves high prediction accuracy while maintaining interpretability and low computational cost.

---

## Features

- Flood risk prediction
- Logistic Regression based classification
- Data preprocessing and feature engineering
- Confusion Matrix visualization
- Model performance evaluation
- Disaster risk assessment support

---

## Dataset

Source:

https://www.kaggle.com/datasets/oladapokayodeabiodun/pluvial-flood-dataset

Dataset Characteristics:

- 50,000 records
- 20 environmental and infrastructural features
- No missing values
- Clean and structured dataset

Important Features:

- Monsoon Intensity
- Urbanization
- Deforestation
- Climate Change
- River Management
- Wetland Loss
- Drainage Systems
- Dams Quality
- Population Score

---

## Machine Learning Model

Algorithm Used:

- Logistic Regression

Reason for Selection:

- Easy to interpret
- Fast training
- Low computational requirements
- Effective for binary classification

---

## Project Workflow

```text
Dataset
   │
   ▼
Data Preprocessing
   │
   ▼
Feature Engineering
   │
   ▼
Train-Test Split
   │
   ▼
Logistic Regression
   │
   ▼
Prediction
   │
   ▼
Evaluation Metrics
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/flood-prediction.git
```

Move into project folder:

```bash
cd flood-prediction
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

Run the project:

```bash
python "ML proj.py"
```

---

## Evaluation Metrics

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

Reported Results:

| Metric | Score |
|----------|----------|
| Accuracy | 97.94% |
| Precision | 98% |
| Recall | 99% |
| F1 Score | 99% |

---

## Sample Output

```text
Accuracy: 0.9794

Confusion Matrix:
[[TN FP]
 [FN TP]]
```

---

## Future Improvements

- Random Forest implementation
- XGBoost integration
- Real-time weather API integration
- GIS and remote sensing data support
- Deep Learning based forecasting
- Web dashboard deployment

---

## Research Reference

This project was developed as part of the Machine Learning course at Ramaiah Institute of Technology and is based on the study:

"Flood Risk Prediction Using Logistic Regression: A Machine Learning Approach on Environmental and Infrastructural Indicators"

---

## Authors

Nithin M (1MS23IS408)

Lalith Raju S (1MS23IS405)

Department of Information Science and Engineering

Ramaiah Institute of Technology

---

## License

This project is intended for educational and research purposes.
