"""Flask backend for Movie Recommender."""
from flask import Flask, render_template, request, jsonify
from recommender import MovieRecommender

app = Flask(__name__)
recommender = None


def get_recommender():
    global recommender
    if recommender is None:
        recommender = MovieRecommender()
    return recommender


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/search")
def search():
    q = request.args.get("q", "").strip()
    if len(q) < 2:
        return jsonify([])
    results = get_recommender().search_titles(q, limit=8)
    return jsonify(results)


@app.route("/api/recommend")
def recommend():
    title = request.args.get("title", "").strip()
    if not title:
        return jsonify({"error": "No title provided"}), 400

    rec = get_recommender()
    movie_info = rec.get_movie_info(title)
    if not movie_info:
        return jsonify({"error": f"Movie '{title}' not found"}), 404

    recommendations = rec.get_recommendations(title, n=5)
    return jsonify({
        "movie": movie_info,
        "recommendations": recommendations
    })


@app.route("/api/stats")
def stats():
    rec = get_recommender()
    return jsonify({
        "total_movies": len(rec.df),
        "matrix_shape": list(rec.tfidf_matrix.shape),
        "features": rec.tfidf_matrix.shape[1]
    })


if __name__ == "__main__":
    print("Loading recommendation engine...")
    get_recommender()
    print("Server ready!")
    app.run(debug=True, port=5000)
