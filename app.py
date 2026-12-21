from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from pathlib import Path
from scipy.sparse import csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)


# Load dataset and build ML models
def load_data():
    from pathlib import Path

    BASE_DIR = Path(__file__).resolve().parent

    movies = pd.read_csv(BASE_DIR / "data" / "movies.csv")
    ratings = pd.read_csv(BASE_DIR / "data" / "ratings.csv")

    movies = movies.dropna(subset=["title", "genres"])
    movies = movies.drop_duplicates(subset=["movieId"]).reset_index(drop=True)

    movies["features"] = (
        movies["title"].fillna("") + " " +
        movies["genres"].fillna("").str.replace("|", " ", regex=False)
    )

    # Content-based model
    vectorizer = TfidfVectorizer(stop_words="english")
    content_matrix = vectorizer.fit_transform(movies["features"])

    # Collaborative filtering model
    movie_index = {
        movie_id: index
        for index, movie_id in enumerate(movies["movieId"])
    }

    ratings["movie_index"] = ratings["movieId"].map(movie_index)
    ratings = ratings.dropna(subset=["movie_index"])

    user_codes, _ = pd.factorize(ratings["userId"])

    rating_matrix = csr_matrix(
        (
            ratings["rating"].to_numpy(),
            (
                ratings["movie_index"].astype(int).to_numpy(),
                user_codes
            )
        ),
        shape=(len(movies), len(np.unique(user_codes)))
    )

    # Rating statistics
    stats = ratings.groupby("movieId")["rating"].agg(
        average_rating="mean",
        rating_count="count"
    )

    movies = movies.merge(stats, on="movieId", how="left")

    movies["average_rating"] = movies["average_rating"].fillna(0)
    movies["rating_count"] = movies["rating_count"].fillna(0)

    return movies, ratings, content_matrix, rating_matrix


movies, ratings, content_matrix, rating_matrix = load_data()


# Recommendation engine
def recommend_movies(movie_name, count, method):

    matches = movies[
        movies["title"].str.casefold() == movie_name.casefold()
    ]

    if matches.empty:
        return None

    index = matches.index[0]

    content_scores = cosine_similarity(
        content_matrix[index],
        content_matrix
    ).flatten()

    collaborative_scores = cosine_similarity(
        rating_matrix[index],
        rating_matrix
    ).flatten()

    if method == "Content-based":
        scores = content_scores

    elif method == "Collaborative":
        scores = collaborative_scores

    else:
        scores = (
            0.55 * content_scores +
            0.45 * collaborative_scores
        )

    scores[index] = -1

    top_indices = np.argsort(scores)[::-1][:count]

    results = []

    for movie_index in top_indices:

        movie = movies.iloc[movie_index]

        results.append({
            "title": movie["title"],
            "genres": movie["genres"].replace("|", " · "),
            "rating": round(float(movie["average_rating"]), 2),
            "rating_count": int(movie["rating_count"]),
            "match": round(float(scores[movie_index]) * 100, 1)
        })

    return results


# Home page
@app.route("/")
def home():

    return render_template(
        "index.html",
        movie_count=len(movies),
        rating_count=len(ratings)
    )


# Movie search data
@app.route("/api/movies")
def get_movies():

    return jsonify(sorted(movies["title"].unique().tolist()))


# Recommendations API
@app.route("/api/recommend", methods=["POST"])
def get_recommendations():

    data = request.get_json()

    movie_name = data.get("movie", "")
    method = data.get("method", "Hybrid")
    count = int(data.get("count", 5))

    if method not in ["Hybrid", "Content-based", "Collaborative"]:
        return jsonify({"error": "Invalid recommendation method"}), 400

    count = max(3, min(count, 15))

    results = recommend_movies(movie_name, count, method)

    if results is None:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify({
        "selected_movie": movie_name,
        "method": method,
        "recommendations": results
    })


if __name__ == "__main__":
    app.run(debug=True)
