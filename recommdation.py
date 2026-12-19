# recommendation.py
# Movie Recommendation System using Collaborative Filtering

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Sample user ratings dataset
data = {
    "User": [
        "Aakash", "Aakash", "Aakash",
        "Rahul", "Rahul", "Rahul", "Rahul",
        "Priya", "Priya", "Priya",
        "Neha", "Neha", "Neha"
    ],
    "Movie": [
        "Avengers", "Batman", "Inception",
        "Avengers", "Batman", "Inception", "Interstellar",
        "Batman", "Titanic", "Avatar",
        "Avengers", "Interstellar", "Avatar"
    ],
    "Rating": [
        5, 4, 5,
        5, 4, 4, 5,
        5, 4, 3,
        4, 5, 4
    ]
}

df = pd.DataFrame(data)

# Create user-movie rating matrix
ratings = df.pivot_table(
    index="User",
    columns="Movie",
    values="Rating"
).fillna(0)

print("User Movie Rating Matrix:")
print(ratings)

# Calculate similarity between users
similarity = cosine_similarity(ratings)

similarity_df = pd.DataFrame(
    similarity,
    index=ratings.index,
    columns=ratings.index
)

# Recommendation function
def recommend_movies(user, top_n=3):

    if user not in ratings.index:
        print("User not found!")
        return

    # Find similar users
    similar_users = similarity_df[user].drop(user)

    # Movies already rated by the user
    watched = ratings.loc[user]
    watched_movies = watched[watched > 0].index

    scores = {}

    # Calculate weighted recommendation scores
    for movie in ratings.columns:

        if movie in watched_movies:
            continue

        total_score = 0
        total_similarity = 0

        for other_user in similar_users.index:

            rating = ratings.loc[other_user, movie]
            sim = similar_users[other_user]

            if rating > 0 and sim > 0:
                total_score += rating * sim
                total_similarity += sim

        if total_similarity > 0:
            scores[movie] = total_score / total_similarity

    # Rank movies by predicted rating
    recommendations = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print(f"\nTop {top_n} recommendations for {user}:")

    for i, (movie, score) in enumerate(
        recommendations[:top_n], start=1
    ):
        print(f"{i}. {movie} - Score: {score:.2f}")


# Main program
if __name__ == "__main__":

    print("\nAvailable Users:")
    print(", ".join(ratings.index))

    user = input("\nEnter your username: ").strip()

    recommend_movies(user)