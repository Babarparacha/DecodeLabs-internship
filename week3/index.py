# =====================================================
# DECODELABS - PROJECT 3: AI RECOMMENDATION LOGIC
# Goal: Build a Simple Recommendation System
# =====================================================

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# -----------------------------------------------------
# Dataset
# -----------------------------------------------------

movies = [
    {
        "title": "Interstellar",
        "genres": "sci-fi space adventure science"
    },
    {
        "title": "Inception",
        "genres": "sci-fi action thriller mind-bending"
    },
    {
        "title": "The Dark Knight",
        "genres": "action crime superhero thriller"
    },
    {
        "title": "Avengers Endgame",
        "genres": "action superhero adventure sci-fi"
    },
    {
        "title": "Titanic",
        "genres": "romance drama emotional"
    },
    {
        "title": "The Notebook",
        "genres": "romance drama love"
    },
    {
        "title": "John Wick",
        "genres": "action crime thriller"
    },
    {
        "title": "Coco",
        "genres": "animation family emotional fantasy"
    },
    {
        "title": "Toy Story",
        "genres": "animation family comedy"
    },
    {
        "title": "The Matrix",
        "genres": "sci-fi action futuristic technology"
    }
]

df = pd.DataFrame(movies)

# -----------------------------------------------------
# Convert text into vectors
# -----------------------------------------------------

vectorizer = CountVectorizer()
feature_matrix = vectorizer.fit_transform(df["genres"])

# -----------------------------------------------------
# Recommendation Function
# -----------------------------------------------------

def recommend_movies(user_interest, top_n=5):
    """
    Recommend movies based on user interest.
    """

    # Transform user interest into vector
    user_vector = vectorizer.transform([user_interest])

    # Calculate similarity scores
    similarity_scores = cosine_similarity(
        user_vector,
        feature_matrix
    )[0]

    # Add similarity scores to dataframe
    df["similarity"] = similarity_scores

    # Sort recommendations
    recommendations = (
        df.sort_values(
            by="similarity",
            ascending=False
        )
        .head(top_n)
    )

    return recommendations


# -----------------------------------------------------
# User Input
# -----------------------------------------------------

print("=" * 60)
print("🎬 AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 60)

print("\nAvailable Interests Examples:")
print("action")
print("romance")
print("sci-fi")
print("animation")
print("superhero")
print("thriller")
print("family")

user_interest = input(
    "\nEnter your interests: "
)

# -----------------------------------------------------
# Get Recommendations
# -----------------------------------------------------

results = recommend_movies(user_interest)

print("\n⭐ Recommended Movies For You:\n")

for index, row in results.iterrows():
    print(
        f"{row['title']} "
        f"(Similarity Score: {row['similarity']:.2f})"
    )

print("\nThank you for using the recommendation system!")