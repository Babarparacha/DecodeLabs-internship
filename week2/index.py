# =====================================================
# DECODELABS - PROJECT 2: DATA CLASSIFICATION USING AI
# Goal: Build a KNN Classifier on Iris Dataset
# =====================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, 
    confusion_matrix, 
    classification_report, 
    f1_score
)
import warnings
warnings.filterwarnings('ignore')

# ====================== 1. LOAD DATASET ======================
print("🔄 Loading Iris Dataset...")
iris = load_iris()

# Convert to DataFrame for better understanding
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['species'] = iris.target
df['species_name'] = df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})

print(f"✅ Dataset Loaded: {df.shape[0]} samples, {df.shape[1]-2} features")
print("\n--- First 5 rows ---")
print(df.head())

print("\n--- Class Distribution ---")
print(df['species_name'].value_counts())

# ====================== 2. EXPLORATORY ANALYSIS ======================
print("\n📊 Basic Statistics:")
print(df.describe())

# Visualize feature distributions
plt.figure(figsize=(12, 8))
for i, feature in enumerate(iris.feature_names):
    plt.subplot(2, 2, i+1)
    sns.histplot(data=df, x=feature, hue='species_name', kde=True, palette='viridis')
    plt.title(f'Distribution of {feature}')
plt.tight_layout()
plt.show()

# Pairplot
plt.figure(figsize=(10, 8))
sns.pairplot(df, hue='species_name', palette='viridis')
plt.suptitle("Iris Dataset - Pairplot", y=1.02)
plt.show()

# ====================== 3. FEATURE SCALING ======================
print("\n⚖️ Applying Feature Scaling (StandardScaler)...")

X = iris.data  # Features
y = iris.target  # Labels

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ====================== 4. TRAIN-TEST SPLIT ======================
print("\n🔀 Splitting data into Train & Test sets...")

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, 
    test_size=0.20, 
    random_state=42, 
    shuffle=True,
    stratify=y
)

print(f"Training samples: {X_train.shape[0]}")
print(f"Testing samples: {X_test.shape[0]}")

# ====================== 5. MODEL TRAINING (KNN) ======================
print("\n🤖 Training K-Nearest Neighbors Classifier...")

# Using K=5 as shown in the project slides
knn = KNeighborsClassifier(n_neighbors=5)

# Fit the model
knn.fit(X_train, y_train)

print("✅ Model trained successfully!")

# ====================== 6. PREDICTION ======================
y_pred = knn.predict(X_test)

# ====================== 7. MODEL EVALUATION ======================
print("\n📈 MODEL EVALUATION")

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")

# F1 Score (macro average)
f1 = f1_score(y_test, y_pred, average='macro')
print(f"F1 Score (Macro): {f1:.4f}")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

# Detailed Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# Visualize Confusion Matrix
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=iris.target_names, 
            yticklabels=iris.target_names)
plt.title('Confusion Matrix - KNN Classifier')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.show()

# ====================== 8. FINDING OPTIMAL K (Bonus) ======================
print("\n🔍 Finding Optimal K value...")

error_rates = []
k_values = range(1, 21)

for k in k_values:
    knn_temp = KNeighborsClassifier(n_neighbors=k)
    knn_temp.fit(X_train, y_train)
    pred_k = knn_temp.predict(X_test)
    error_rates.append(1 - accuracy_score(y_test, pred_k))

plt.figure(figsize=(10, 6))
plt.plot(k_values, error_rates, marker='o', linestyle='--', color='b')
plt.title('Error Rate vs K Value')
plt.xlabel('K')
plt.ylabel('Error Rate')
plt.xticks(k_values)
plt.grid(True)
plt.show()

optimal_k = k_values[np.argmin(error_rates)]
print(f"Optimal K value appears to be around: {optimal_k}")

# ====================== 9. FINAL MODEL WITH OPTIMAL K ======================
print(f"\n🏆 Training final model with K={optimal_k}...")

final_knn = KNeighborsClassifier(n_neighbors=optimal_k)
final_knn.fit(X_train, y_train)
final_pred = final_knn.predict(X_test)

print(f"Final Model Accuracy: {accuracy_score(y_test, final_pred):.4f}")

# ====================== 10. SAVE MODEL (Optional) ======================
import joblib
joblib.dump(final_knn, 'knn_iris_classifier.pkl')
joblib.dump(scaler, 'scaler_iris.pkl')
print("\n💾 Model and scaler saved as 'knn_iris_classifier.pkl' and 'scaler_iris.pkl'")

print("\n🎉 Project 2 Completed Successfully!")
print("You have successfully built a supervised classification model using KNN.")
print("This demonstrates the full ML pipeline: Load → Preprocess → Train → Evaluate")