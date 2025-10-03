from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load datasets
movies = pd.read_csv('datasets/movies.csv')
songs = pd.read_csv('datasets/songs.csv')

# Movie recommendation based on title search
def recommend_movies(query):
    results = movies[movies['title'].str.contains(query, case=False)]
    return results.to_dict(orient='records')

# Song recommendation based on title search
def recommend_songs(query):
    results = songs[songs['title'].str.contains(query, case=False)]
    return results.to_dict(orient='records')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/movies', methods=['POST'])
def movie_results():
    query = request.form['query']
    recommendations = recommend_movies(query)
    return render_template('movies.html', query=query, recommendations=recommendations)

@app.route('/songs', methods=['POST'])
def song_results():
    query = request.form['query']
    recommendations = recommend_songs(query)
    return render_template('songs.html', query=query, recommendations=recommendations)

if __name__ == '__main__':
    app.run(debug=True)