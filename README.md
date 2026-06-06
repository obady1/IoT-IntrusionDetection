# IoT Attack Detection using Logistic Regression

A machine learning project for binary classification of IoT network traffic using the RT-IoT2022 dataset. The system preprocesses network traffic features, performs feature engineering, trains a Logistic Regression model, and evaluates its ability to distinguish between normal and malicious activity.

> Note: The project name is inferred from the source code and dataset usage.

---

## Overview

This project builds a binary intrusion detection model for IoT environments.

The original Attack_type labels are transformed into:

| Class | Value |
|---------|---------|
| Normal Traffic | 0 |
| Attack Traffic | 1 |

The model is trained using Logistic Regression with regularization and class balancing instead of oversampling techniques.

---

## Features

| Feature | Description |
|----------|-------------|
| Dataset Loading | Loads the RT-IoT2022 dataset from CSV |
| Data Cleaning | Removes unnecessary and leakage-prone features |
| Target Engineering | Converts attack categories into binary classes |
| Label Encoding | Encodes categorical variables |
| Missing Value Handling | Replaces missing values with zero |
| Feature Scaling | Standardizes numerical features |
| Stratified Train/Test Split | Preserves class distribution during splitting |
| Logistic Regression Training | Trains a regularized classification model |
| Class Imbalance Handling | Uses class weights instead of SMOTE |
| Performance Evaluation | Generates accuracy, classification report, and confusion matrix |

---

## Technologies Used

### Programming Language

- Python

### Libraries

| Library | Purpose |
|----------|----------|
| pandas | Data loading and preprocessing |
| numpy | Numerical operations |
| matplotlib | Imported for visualization (not used in current implementation) |
| scikit-learn | Machine learning pipeline and evaluation |
| warnings | Warning suppression |

---

## Project Structure

Iot.py
│
├── Dataset Loading
├── Target Engineering
├── Feature Selection
├── Data Preprocessing
│   ├── Label Encoding
│   ├── Missing Value Handling
│   └── Feature Scaling
├── Train/Test Split
├── Model Training
├── Evaluation
└── Main Execution Entry Point

---

## Dataset

The project expects a dataset file named:

RT_IoT2022.csv

The dataset is loaded using:

pd.read_csv("RT_IoT2022.csv")

---

## Data Preprocessing Pipeline

### 1. Remove Index Leakage Column

If present, the following column is removed:

Unnamed: 0

---

### 2. Binary Target Creation

The following traffic types are considered normal:

[
    "mqtt",
    "thing_speak",
    "wipro_bulb_dataset"
]

Target mapping:

| Traffic Type | Binary_Target |
|-------------|---------------|
| Normal Classes | 0 |
| Other Classes | 1 |

---

### 3. Remove Potential Leakage Features

The following columns are removed when available:

[
    "id.orig_p",
    "id.resp_p",
    "service",
    "proto"
]

The original target column is also removed:

Attack_type

---

### 4. Categorical Encoding

All categorical columns are transformed using:

LabelEncoder

---

### 5. Missing Value Handling

df.fillna(0)

---

### 6. Feature Scaling

The project standardizes features using:

StandardScaler

---

## Train-Test Split

Dataset split configuration:

test_size = 0.2
random_state = 42
stratify = y

This results in:

- 80% Training Data
- 20% Testing Data

---

## Model

### Algorithm

Logistic Regression

### Configuration

LogisticRegression(
    C=0.1,
    max_iter=1000,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

### Training Strategy

The code explicitly trains without SMOTE:

Training WITHOUT SMOTE to simulate realistic imbalance challenge

Instead, class imbalance is handled using:

class_weight="balanced"

---

## Evaluation Metrics

The model evaluates performance using:

### Accuracy

accuracy_score()

### Classification Report

classification_report()

Provides:

- Precision
- Recall
- F1-Score
- Support

---

### Confusion Matrix

confusion_matrix()

Used to analyze prediction distribution.

---

## Requirements
