from flask import Flask, render_template, request
from predict import predict_rating
from fetch_api import get_movie

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_id = int(request.form['user_id'])
    movie_name = request.form['movie_name']

    movie = get_movie(movie_name)

    if movie:
        movie_id = hash(movie_name) % 1000
        rating = predict_rating(user_id, movie_id)

        return render_template('result.html',
                               movie=movie,
                               rating=rating)

    return "Movie not found!"

if __name__ == '__main__':
    app.run(debug=True)
