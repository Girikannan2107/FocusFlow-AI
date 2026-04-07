import pickle
import os

def load_model():
    model_path = "model/model.pkl"
    if not os.path.exists(model_path):
        return None
    with open(model_path, "rb") as f:
        return pickle.load(f)

def predict_rating(user_id, movie_id):
    model_data = load_model()
    if not model_data:
        return 0.0
    
    # Simple predicted rating: movie mean or global mean fallback
    movie_means = model_data.get('movie_means', {})
    global_mean = model_data.get('global_mean', 3.5)
    
    # In a real app, user biases or user-item similarity would be used here.
    return round(movie_means.get(movie_id, global_mean), 2)
