from pathlib import Path
import csv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class Recommender:
    def __init__(self):
        with (Path(__file__).parent / 'movies.csv').open(encoding='utf-8', newline='') as f:
            self.movies = list(csv.DictReader(f))
        self.vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
        self.features = self.vectorizer.fit_transform([m['genre'] + ' ' + m['genre'] + ' ' + m['description'] for m in self.movies])
        self.genres = sorted({g for m in self.movies for g in m['genre'].split()})
    def recommend(self, title, genre='', limit=6):
        idx = next((i for i,m in enumerate(self.movies) if m['title'].casefold() == title.casefold()), None)
        if idx is None:
            raise ValueError('Choose a movie from the catalog.')
        scores = cosine_similarity(self.features[idx], self.features).ravel()
        order = sorted(range(len(scores)), key=lambda i: (-scores[i], self.movies[i]['title']))
        return [dict(self.movies[i], similarity=round(float(scores[i])*100,1)) for i in order if i != idx and scores[i] > 0 and (not genre or genre in self.movies[i]['genre'].split())][:limit]
