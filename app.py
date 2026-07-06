from pathlib import Path
import os
from dotenv import dotenv_values

# Prevent Flask's debug-mode auto .env loader from re-reading files and emitting
# duplicate python-dotenv parse warnings during reload.
os.environ.setdefault('PYTHON_DOTENV_DISABLED', '1')

BASE_DIR = Path(__file__).resolve().parent
dotenv_path = BASE_DIR / '.env'
if dotenv_path.exists():
    for key, value in dotenv_values(dotenv_path).items():
        if key and value is not None and key not in os.environ:
            os.environ[key] = value

from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import heapq
import json
import requests

MODEL_PATH = BASE_DIR / 'models' / 'movie_recommender.pkl'
MOVIES_PATH = BASE_DIR / 'models' / 'movies.pkl'
RATINGS_PATH = BASE_DIR / 'models' / 'ratings.pkl'
LINKS_PATH = BASE_DIR / 'data' / 'links.csv'
CACHE_DIR = BASE_DIR / 'static' / 'cache'
CACHE_DIR.mkdir(parents=True, exist_ok=True)

TMDB_API_KEY = os.getenv('TMDB_API_KEY')
TMDB_BASE_URL = 'https://api.themoviedb.org/3'

app = Flask(__name__)

# Load model and data once at startup for faster request handling.
model = joblib.load(MODEL_PATH)
movies = joblib.load(MOVIES_PATH)
ratings = joblib.load(RATINGS_PATH)
links = pd.read_csv(LINKS_PATH)

# Normalize the genres column to a string for display.
if 'genres' in movies.columns:
    movies['genres'] = movies['genres'].apply(
        lambda value: ', '.join(value) if isinstance(value, (list, tuple)) else str(value)
    )

# Keep movie metadata indexed by movieId for quick lookup.
movies_index = movies.set_index('movieId')

# Pre-compute some stats for the UI cards
n_movies = int(movies.shape[0])
n_users = int(ratings['userId'].nunique())
n_ratings = int(ratings.shape[0])
model_name = 'SVD Collaborative Filtering'

available_genres = sorted([g for g in set(sum([movie.split(',') if isinstance(movie, str) else [] for movie in movies['genres']], [])) if g])

# Build a mapping from MovieLens id to TMDb id
movie_tmdb_map = dict(zip(links['movieId'], links['tmdbId']))

RECOMMENDATIONS_PER_PAGE = 20
IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'


def get_user_recommendations(user_id: int, top_n: int = 20):
    """Return top N movie recommendations for a valid user ID."""
    try:
        model.trainset.to_inner_uid(user_id)
    except ValueError:
        raise ValueError('User ID not found. Please enter a valid user.')

    rated_movies = set(ratings[ratings['userId'] == user_id]['movieId'].tolist())
    predictions = []

    for movie_id, movie_row in movies_index.iterrows():
        if movie_id in rated_movies:
            continue
        try:
            prediction = model.predict(user_id, movie_id)
            predictions.append((prediction.est, movie_id))
        except Exception:
            continue

    top_predictions = heapq.nlargest(top_n, predictions, key=lambda item: item[0])
    recommendations = []

    for score, movie_id in top_predictions:
        movie = movies_index.loc[movie_id]
        recommendations.append(
            {
                'movieId': movie_id,
                'title': movie['title'],
                'genres': movie['genres'],
                'predicted_rating': f'{score:.2f}',
                'tmdbId': int(movie_tmdb_map.get(movie_id, 0)) if movie_id in movie_tmdb_map else None,
            }
        )

    return recommendations


def fetch_tmdb_data(movie_id: int):
    """Fetch movie meta from TMDb and cache responses locally."""
    tmdb_id = movie_tmdb_map.get(movie_id)
    if not tmdb_id:
        return None

    cache_path = CACHE_DIR / f'{movie_id}.json'
    if cache_path.exists():
        try:
            return json.loads(cache_path.read_text(encoding='utf-8'))
        except Exception:
            pass

    if not TMDB_API_KEY:
        return None

    url = f'{TMDB_BASE_URL}/movie/{int(tmdb_id)}'
    params = {'api_key': TMDB_API_KEY, 'language': 'en-US'}
    response = requests.get(url, params=params, timeout=10)
    if response.status_code != 200:
        return None

    data = response.json()
    cache_path.write_text(json.dumps(data), encoding='utf-8')
    return data


def build_movie_cards(recommendations):
    cards = []
    for movie in recommendations:
        meta = fetch_tmdb_data(movie['movieId'])
        cards.append(
            {
                **movie,
                'poster_path': meta.get('poster_path') if meta else None,
                'backdrop_path': meta.get('backdrop_path') if meta else None,
                'overview': meta.get('overview') if meta else 'Overview not available.',
                'release_date': meta.get('release_date') if meta else 'N/A',
                'runtime': meta.get('runtime') if meta else 'N/A',
            }
        )
    return cards


@app.route('/', methods=['GET'])
def home():
    sample_users = [1, 25, 50, 100, 250, 610]
    return render_template(
        'index.html',
        movies_count=n_movies,
        users_count=n_users,
        ratings_count=n_ratings,
        model_name=model_name,
        sample_users=sample_users,
        genres=available_genres,
    )


@app.route('/recommendations', methods=['GET', 'POST'])
def recommendations():
    recommendations = []
    user_id_value = ''
    error = None

    if request.method == 'POST':
        user_id_value = request.form.get('user_id', '').strip()
        if not user_id_value.isdigit():
            error = 'Please enter a valid numeric User ID.'
            return render_template('recommendations.html', user_id=user_id_value, recommendations=recommendations, error=error)

        user_id = int(user_id_value)
        try:
            raw_recommendations = get_user_recommendations(user_id)
            recommendations = build_movie_cards(raw_recommendations)
        except ValueError as err:
            error = str(err)
        except Exception:
            error = 'Unable to generate recommendations at this time. Please try again later.'

    return render_template('recommendations.html', user_id=user_id_value, recommendations=recommendations, error=error)


@app.route('/discover', methods=['GET', 'POST'])
def discover():
    query = request.args.get('query', '').strip()
    genre = request.args.get('genre', '')
    sort = request.args.get('sort', 'highest')

    movies_list = movies.copy()
    if query:
        movies_list = movies_list[movies_list['title'].str.contains(query, case=False, na=False)]
    if genre:
        movies_list = movies_list[movies_list['genres'].str.contains(genre, case=False, na=False)]

    if sort == 'highest':
        movies_list['score'] = movies_list['movieId'].apply(lambda mid: float(model.predict(1, mid).est) if mid in movies_index.index else 0)
        movies_list = movies_list.sort_values('score', ascending=False)
    elif sort == 'newest':
        movies_list = movies_list.sort_values('year', ascending=False)
    else:
        movies_list = movies_list.sort_values('title', ascending=True)

    movies_list = movies_list.head(80)
    movie_cards = []
    for _, row in movies_list.iterrows():
        tmdb_id = movie_tmdb_map.get(row['movieId'])
        poster = None
        if tmdb_id:
            meta = fetch_tmdb_data(row['movieId'])
            poster = meta.get('poster_path') if meta else None
        movie_cards.append(
            {
                'movieId': row['movieId'],
                'title': row['title'],
                'genres': row['genres'],
                'poster_path': poster,
            }
        )

    return render_template('discover.html', genres=available_genres, movies=movie_cards, query=query, selected_genre=genre, sort=sort)


@app.route('/new-user', methods=['GET', 'POST'])
def new_user():
    recommendations = []
    if request.method == 'POST':
        favorite_genre = request.form.get('favorite_genre', '')
        favorite_era = request.form.get('favorite_era', '')
        min_rating = float(request.form.get('min_rating', 3.0))

        filtered = movies.copy()
        if favorite_genre:
            filtered = filtered[filtered['genres'].str.contains(favorite_genre, case=False, na=False)]
        if favorite_era:
            if favorite_era == '80s':
                filtered = filtered[filtered['year'].between(1980, 1989)]
            elif favorite_era == '90s':
                filtered = filtered[filtered['year'].between(1990, 1999)]
            elif favorite_era == '2000s':
                filtered = filtered[filtered['year'].between(2000, 2009)]
            elif favorite_era == '2010s':
                filtered = filtered[filtered['year'].between(2010, 2019)]
        filtered = filtered[filtered['year'].notna()]

        scored = []
        for _, row in filtered.iterrows():
            score = float(model.predict(1, row['movieId']).est)
            if score >= min_rating:
                scored.append((score, row['movieId']))

        top_movies = heapq.nlargest(20, scored, key=lambda item: item[0])
        recommendations = build_movie_cards([
            {
                'movieId': movie_id,
                'title': movies_index.loc[movie_id]['title'],
                'genres': movies_index.loc[movie_id]['genres'],
                'predicted_rating': f'{score:.2f}',
                'tmdbId': int(movie_tmdb_map.get(movie_id, 0)) if movie_id in movie_tmdb_map else None,
            }
            for score, movie_id in top_movies
        ])

    return render_template('new_user.html', genres=available_genres, recommendations=recommendations)


@app.route('/about', methods=['GET'])
def about():
    return render_template('about.html')


@app.route('/movie/<int:movie_id>', methods=['GET'])
def movie_details(movie_id):
    meta = fetch_tmdb_data(movie_id)
    if not meta:
        return jsonify({'error': 'Movie metadata not available.'}), 404
    movie_row = movies_index.loc[movie_id]
    return jsonify({
        'title': movie_row['title'],
        'genres': movie_row['genres'],
        'poster_path': meta.get('poster_path'),
        'backdrop_path': meta.get('backdrop_path'),
        'overview': meta.get('overview'),
        'release_date': meta.get('release_date'),
        'runtime': meta.get('runtime'),
        'rating': request.args.get('rating', 'N/A'),
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
