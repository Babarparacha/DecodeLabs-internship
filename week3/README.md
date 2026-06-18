# AI Recommendation Logic System

## Project Overview

This project is developed as part of DecodeLabs Artificial Intelligence Project 3.

The goal is to build a simple recommendation system that suggests movies based on user preferences using similarity matching techniques.

The recommendation engine compares user interests with movie genres and returns the most relevant recommendations.

---

## Features

- Accepts user interests as input
- Uses Natural Language Processing (NLP)
- Converts text into numerical vectors
- Calculates similarity using Cosine Similarity
- Recommends Top 5 matching movies
- Displays similarity scores

---

## Technologies Used

- Python
- Pandas
- Scikit-Learn

---

## Dataset

The project uses a small movie dataset containing:

- Movie Title
- Genres

Example:

| Title | Genres |
|---------|---------|
| Interstellar | sci-fi space adventure science |
| Titanic | romance drama emotional |
| John Wick | action crime thriller |

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/ai-recommendation-system.git
```

### 2. Navigate to Project Folder

```bash
cd ai-recommendation-system
```

### 3. Install Dependencies

```bash
pip install pandas scikit-learn
```

---

## Run The Project

```bash
python recommendation_system.py
```

---

## Example Output

```text
============================================================
🎬 AI MOVIE RECOMMENDATION SYSTEM
============================================================

Enter your interests: action thriller

⭐ Recommended Movies For You:

John Wick (Similarity Score: 0.82)
The Dark Knight (Similarity Score: 0.82)
Inception (Similarity Score: 0.71)
Avengers Endgame (Similarity Score: 0.41)
The Matrix (Similarity Score: 0.35)
```

---

## How It Works

### Step 1: User Input

The user enters interests such as:

```text
action thriller
```

### Step 2: Text Vectorization

The genres are converted into numerical vectors using:

```python
CountVectorizer()
```

### Step 3: Similarity Calculation

Cosine Similarity measures how closely the user's interests match movie genres.

```python
cosine_similarity()
```

### Step 4: Recommendations

Movies are ranked based on similarity score and the top recommendations are displayed.

---

## Learning Outcomes

By completing this project, you will understand:

- Recommendation Systems
- Content-Based Filtering
- Text Vectorization
- Cosine Similarity
- Pattern Matching Logic
- Basic NLP Concepts

---

## Future Improvements

- Larger movie database
- User ratings system
- Personalized profiles
- Genre weighting
- Web application using Flask or Streamlit
- Machine Learning based recommendations

---

## Author

DecodeLabs AI Project 3

Artificial Intelligence Recommendation Logic System