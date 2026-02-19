"""Movie Recommendation Engine using TF-IDF Vectorization and Cosine Similarity."""
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:
    def __init__(self, csv_path="data/movies.csv"):
        self.df = pd.read_csv(csv_path)
        # Fill NaN separately for string vs numeric columns
        for col in self.df.select_dtypes(include="object").columns:
            self.df[col] = self.df[col].fillna("")
        for col in self.df.select_dtypes(include="number").columns:
            self.df[col] = self.df[col].fillna(0)
        self._build_vectors()

    def _build_vectors(self):
        """Combine text features and build TF-IDF matrix + cosine similarity."""
        self.df["combined"] = (
            self.df["overview"] + " " +
            self.df["genres"].str.replace("|", " ", regex=False) + " " +
            self.df["keywords"].str.replace("|", " ", regex=False) + " " +
            self.df["cast"] + " " +
            self.df["director"]
        )

        self.tfidf = TfidfVectorizer(
            max_features=5000,
            stop_words="english",
            ngram_range=(1, 2)
        )
        self.tfidf_matrix = self.tfidf.fit_transform(self.df["combined"])
        self.cosine_sim = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)

        # Build title-to-index map (lowercase for fuzzy matching)
        self.title_to_idx = {}
        for idx, title in enumerate(self.df["title"]):
            self.title_to_idx[title.lower()] = idx

    def search_titles(self, query, limit=10):
        """Return movie titles that contain the query string."""
        query_lower = query.lower()
        results = []
        for _, row in self.df.iterrows():
            if query_lower in row["title"].lower():
                results.append({
                    "title": row["title"],
                    "genres": row["genres"],
                    "year": int(row["release_year"]) if row["release_year"] else 0,
                    "rating": float(row["vote_average"]) if row["vote_average"] else 0,
                })
                if len(results) >= limit:
                    break
        return results

    def get_recommendations(self, title, n=5):
        """Get top N similar movies for a given title."""
        title_lower = title.lower()
        if title_lower not in self.title_to_idx:
            return None

        idx = self.title_to_idx[title_lower]
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        # Skip the first one (itself)
        sim_scores = sim_scores[1:n + 1]

        results = []
        for i, score in sim_scores:
            row = self.df.iloc[i]
            results.append({
                "title": row["title"],
                "overview": row["overview"],
                "genres": row["genres"],
                "cast": row["cast"],
                "director": row["director"],
                "rating": float(row["vote_average"]) if row["vote_average"] else 0,
                "year": int(row["release_year"]) if row["release_year"] else 0,
                "similarity": round(float(score), 4),
                "poster_path": row["poster_path"],
            })
        return results

    def get_movie_info(self, title):
        """Get info for a single movie."""
        title_lower = title.lower()
        if title_lower not in self.title_to_idx:
            return None
        idx = self.title_to_idx[title_lower]
        row = self.df.iloc[idx]
        return {
            "title": row["title"],
            "overview": row["overview"],
            "genres": row["genres"],
            "cast": row["cast"],
            "director": row["director"],
            "rating": float(row["vote_average"]) if row["vote_average"] else 0,
            "year": int(row["release_year"]) if row["release_year"] else 0,
        }


if __name__ == "__main__":
    rec = MovieRecommender()
    print(f"Loaded {len(rec.df)} movies")
    print(f"TF-IDF matrix shape: {rec.tfidf_matrix.shape}")
    print("\nRecommendations for 'The Dark Knight':")
    recs = rec.get_recommendations("The Dark Knight")
    if recs:
        for r in recs:
            print(f"  - {r['title']} ({r['year']}) [similarity: {r['similarity']}]")
