import pandas as pd
import pickle
import os

# Create model directory if it doesn't exist
if not os.path.exists("model"):
    os.makedirs("model")

# Load data
df = pd.read_csv("data/ratings.csv")

# Simple recommendation logic:
# For this small dataset, we'll store the mean rating per movie
# and use the global mean as a fallback.
movie_means = df.groupby('movie_id')['rating'].mean().to_dict()
global_mean = df['rating'].mean()

model_data = {
    'movie_means': movie_means,
    'global_mean': global_mean,
    'raw_data': df.to_dict()
}

with open("model/model.pkl", "wb") as f:
    pickle.dump(model_data, f)

print("Model trained and saved to model/model.pkl")
