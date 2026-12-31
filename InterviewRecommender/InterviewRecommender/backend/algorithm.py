"""KMeans clustering, Ridge regression and KNN recommendation logic."""
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix, hstack
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import OneHotEncoder

from .preprocessing import CLEAN, preprocess

WEAK_BELOW = 0.6


class Recommender:
    def __init__(self):
        df = pd.read_csv(CLEAN) if CLEAN.exists() else preprocess()
        self.df = df.set_index("id", drop=False)
        text = df["question"] + " " + df["answer"] + " " + df["category"]
        self.tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)).fit_transform(text)
        self.df["cluster"] = KMeans(n_clusters=12, n_init=10, random_state=42).fit_predict(self.tfidf)
        cats = OneHotEncoder().fit_transform(self.df[["category", "cluster"]])
        level = csr_matrix(self.df[["level"]].to_numpy() / 3)
        self.X = hstack([cats, level, self.tfidf]).tocsr()

    def quiz(self, n=15):
        """One random question from each of the n largest topics."""
        topics = self.df["category"].value_counts().index[:n]
        picked = [self.df[self.df["category"] == t].sample(1) for t in topics]
        return pd.concat(picked)[["id", "question", "answer", "category", "difficulty"]].to_dict("records")

    def recommend(self, scores, top_n=10, per_topic=3):
        done = list(scores)
        rows = self.df.index.get_indexer(done)
        todo_rows = np.setdiff1d(np.arange(len(self.df)), rows)
        todo = self.df.iloc[todo_rows]
        y = np.array([scores[i] for i in done])

        # Topic mastery, pulled towards the overall average when attempts are few
        stats = pd.Series(y, index=done).groupby(self.df.loc[done, "category"]).agg(["sum", "count"])
        mastery = (stats["sum"] + y.mean()) / (stats["count"] + 1)

        # Regression: predicted score on unanswered questions
        predicted = np.clip(Ridge(alpha=1.0).fit(self.X[rows], y).predict(self.X[todo_rows]), 0, 1)
        weakness = 1 - todo["category"].map(mastery).fillna(y.mean()).to_numpy()

        # KNN: questions closest to the ones missed
        similarity = np.zeros(len(todo_rows))
        missed = rows[y < 1]
        if len(missed):
            knn = NearestNeighbors(n_neighbors=min(8, len(todo_rows)), metric="cosine")
            dist, pos = knn.fit(self.tfidf[todo_rows]).kneighbors(self.tfidf[missed])
            for miss, ds, ps in zip(y[y < 1], dist, pos):
                similarity[ps] = np.maximum(similarity[ps], (1 - ds) * (1 - miss))
            if similarity.max() > 0:
                similarity /= similarity.max()

        result = todo.assign(
            predicted_score=predicted.round(2),
            priority=(0.5 * weakness + 0.3 * (1 - predicted) + 0.2 * similarity).round(3))
        result = result.sort_values("priority", ascending=False)
        result = result.groupby("category", sort=False).head(per_topic).head(top_n)
        result = result.sort_values("level", kind="stable")
        weak = mastery[mastery < WEAK_BELOW].sort_values()
        return {
            "weak_topics": [{"topic": t, "mastery": round(float(v), 2)} for t, v in weak.items()],
            "recommendations": result[["id", "question", "answer", "category", "difficulty",
                                       "predicted_score", "priority"]].to_dict("records"),
        }
