import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from sklearn.linear_model import LogisticRegression 
import warnings

warnings.filterwarnings('ignore')

def main():
    print("⏳ Loading RT-IoT2022 Dataset...")
    
    try:
        df = pd.read_csv("RT_IoT2022.csv")
        if 'Unnamed: 0' in df.columns:
            df = df.drop(columns=['Unnamed: 0'])
            print("🗑️ Dropped 'Unnamed: 0' column to prevent Index Leakage.")
        print(f" Dataset loaded successfully. Shape: {df.shape}")
    except FileNotFoundError:
        print("Error: 'RT_IoT2022.csv' not found.")
        return
        
    print("Processing target variable into Binary classes...")
    normal_classes = ['mqtt', 'thing_speak', 'wipro_bulb_dataset']
    df['Binary_Target'] = df['Attack_type'].apply(lambda x: 0 if str(x).lower().strip() in normal_classes else 1)

    cols_to_drop = ['id.orig_p', 'id.resp_p', 'service', 'proto']
    existing_cols_to_drop = [col for col in cols_to_drop if col in df.columns]
    if existing_cols_to_drop:
        df = df.drop(columns=existing_cols_to_drop)
        
    if 'Attack_type' in df.columns:
        df = df.drop(['Attack_type'], axis=1)

    print("🛠️ Performing Feature Engineering...")
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
    df = df.fillna(0)

    X = df.drop('Binary_Target', axis=1)
    y = df['Binary_Target']

    print("Splitting data into Train and Test sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    print("Training WITHOUT SMOTE to simulate realistic imbalance challenge...")

    print("Scaling numerical features...")
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    print("Training Logistic Regression Model (Regularized)...")
    
    model = LogisticRegression(
        C=0.1,
        random_state=42,
        n_jobs=-1,
        class_weight='balanced' 
    )
    model.fit(X_train, y_train)
    print(" Training completed!")

    print("\n Evaluating Model Performance on Unseen Test Data...")
    y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    
    print("======================================================")
    print(f"Final Model Accuracy: {accuracy * 100:.2f}%")
    print("======================================================")
    
    print("\ nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Normal (0)', 'Attack (1)']))
    
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

if __name__ == "__main__":
    main()