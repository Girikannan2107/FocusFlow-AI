import requests

API_KEY = "ac065ea9"

def get_movie(movie_name):
    url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={movie_name}"
    
    response = requests.get(url)
    data = response.json()

    if data["Response"] == "True":
        return {
            "title": data["Title"],
            "year": data["Year"],
            "rating": data["imdbRating"],
            "poster": data["Poster"],
            "plot": data["Plot"]
        }
    return None