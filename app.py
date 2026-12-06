from flask import Flask, render_template, request, jsonify
from model import Recommender

app = Flask(__name__)
engine = Recommender()

@app.route('/', methods=['GET', 'POST'])
def index():
    title = request.form.get('title', 'Interstellar')
    genre = request.form.get('genre', '')
    error = None
    try:
        if genre and genre not in engine.genres:
            raise ValueError('Choose a valid genre.')
        results = engine.recommend(title, genre)
    except ValueError as exc:
        results, error = [], str(exc)
    return render_template('index.html', movies=sorted(engine.movies,key=lambda m:m['title']), genres=engine.genres, title=title, genre=genre, results=results, error=error, count=len(engine.movies))

@app.get('/api/recommend')
def api():
    try:
        genre = request.args.get('genre', '')
        if genre and genre not in engine.genres:
            raise ValueError('Choose a valid genre.')
        return jsonify(recommendations=engine.recommend(request.args.get('title',''), genre))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

if __name__ == '__main__':
    app.run(port=5000)
