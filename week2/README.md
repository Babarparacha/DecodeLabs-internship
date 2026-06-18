# 🌸 DECODELABS Project 2: Iris Flower Classification Using K-Nearest Neighbors (KNN)

## 📌 Project Overview

This project demonstrates a complete Machine Learning classification workflow using the famous Iris Dataset. The goal is to build a supervised learning model using the **K-Nearest Neighbors (KNN)** algorithm to classify iris flowers into three species:

* Setosa
* Versicolor
* Virginica

The project covers the entire ML pipeline from data loading and exploration to model training, evaluation, optimization, and model persistence.

---

## 🎯 Objectives

* Load and explore the Iris dataset
* Perform exploratory data analysis (EDA)
* Apply feature scaling using StandardScaler
* Split data into training and testing sets
* Train a KNN classifier
* Evaluate model performance
* Find the optimal value of K
* Save the trained model for future use

---

## 🛠 Technologies Used

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python       | Programming Language      |
| NumPy        | Numerical Computation     |
| Pandas       | Data Manipulation         |
| Matplotlib   | Data Visualization        |
| Seaborn      | Statistical Visualization |
| Scikit-learn | Machine Learning          |
| Joblib       | Model Serialization       |

---

## 📂 Dataset Information

The project uses the Iris Dataset available directly from Scikit-learn.

### Features

1. Sepal Length (cm)
2. Sepal Width (cm)
3. Petal Length (cm)
4. Petal Width (cm)

### Target Classes

| Class | Species    |
| ----- | ---------- |
| 0     | Setosa     |
| 1     | Versicolor |
| 2     | Virginica  |

### Dataset Size

* Total Samples: 150
* Features: 4
* Classes: 3

---

## 🔄 Machine Learning Pipeline

### 1. Load Dataset

The Iris dataset is loaded using Scikit-learn's built-in dataset loader.

```python
from sklearn.datasets import load_iris

iris = load_iris()
```

---

### 2. Exploratory Data Analysis (EDA)

The project performs:

* Dataset inspection
* Class distribution analysis
* Summary statistics
* Feature distribution plots
* Pairwise relationship visualization

Visualizations include:

* Histograms
* KDE plots
* Pairplots

---

### 3. Feature Scaling

KNN relies on distance calculations, so feature scaling is essential.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

---

### 4. Train-Test Split

The dataset is split into:

* 80% Training Data
* 20% Testing Data

```python
train_test_split(
    X_scaled,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)
```

---

### 5. Model Training

A KNN classifier is trained with:

```python
KNeighborsClassifier(n_neighbors=5)
```

---

### 6. Prediction

Predictions are generated on the test dataset.

```python
y_pred = knn.predict(X_test)
```

---

### 7. Model Evaluation

The following evaluation metrics are used:

#### Accuracy Score

Measures overall prediction accuracy.

#### F1 Score (Macro)

Balances precision and recall across all classes.

#### Confusion Matrix

Provides class-by-class prediction performance.

#### Classification Report

Includes:

* Precision
* Recall
* F1 Score
* Support

---

### 8. Hyperparameter Optimization

The project evaluates K values from 1 to 20.

```python
for k in range(1, 21):
```

The error rate for each K value is calculated and visualized to identify the optimal K.

---

### 9. Final Model Training

The final KNN model is retrained using the optimal K value obtained from the previous step.

---

### 10. Model Saving

The trained model and scaler are saved using Joblib.

```python
joblib.dump(final_knn, 'knn_iris_classifier.pkl')
joblib.dump(scaler, 'scaler_iris.pkl')
```

Generated files:

```text
knn_iris_classifier.pkl
scaler_iris.pkl
```

---

## 📊 Example Output

```text
Accuracy: 1.0000 (100.00%)
F1 Score (Macro): 1.0000

Optimal K value appears to be around: 5

Final Model Accuracy: 1.0000
```

*Results may vary slightly depending on train-test split and random state.*

---

## 📈 Visualizations Generated

The project automatically generates:

1. Feature Distribution Histograms
2. Pairplot Analysis
3. Confusion Matrix Heatmap
4. Error Rate vs K Value Graph

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/iris-knn-classification.git
cd iris-knn-classification
```

Install dependencies:

```bash
pip install numpy pandas matplotlib seaborn scikit-learn joblib
```

---

## ▶️ Running the Project

Execute the Python script:

```bash
python iris_knn_classifier.py
```

---

## 📁 Project Structure

```text
week2/
│
├── iris_knn_classifier.py
├── knn_iris_classifier.pkl
├── scaler_iris.pkl
├── README.md
│
```

---

## 🎓 Learning Outcomes

By completing this project, you will learn:

* Supervised Machine Learning
* Classification Problems
* K-Nearest Neighbors Algorithm
* Data Preprocessing
* Feature Scaling
* Model Evaluation Metrics
* Hyperparameter Tuning
* Model Persistence

---

## 📚 References

* Scikit-learn Documentation
* Iris Dataset by Ronald Fisher
* NumPy Documentation
* Pandas Documentation
* Seaborn Documentation
* Matplotlib Documentation

---

## 👨‍💻 Author

**DECODELABS - AI & Machine Learning Projects**

Project 2: Data Classification Using AI (KNN Classifier)

---

## 🏆 Conclusion

This project successfully demonstrates the complete machine learning workflow using the K-Nearest Neighbors algorithm on the Iris Dataset. It showcases data preprocessing, visualization, model training, evaluation, optimization, and deployment preparation through model serialization.
