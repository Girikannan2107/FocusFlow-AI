# 🎬 CineNexus AI - Personalized Movie Predictor

**CineNexus AI** is a premium, AI-powered movie rating predictor that uses collaborative filtering logic to suggest how much a user might enjoy a specific film. With a modern, responsive dashboard and real-time movie data integration, it provides an immersive movie discovery experience.

![CineMatch Preview](https://img.shields.io/badge/UI-Premium-ff2e63?style=for-the-badge)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Framework-Flask-000000?style=for-the-badge&logo=flask)

## ✨ Features

- **AI Prognostication**: Personalized rating prediction based on a lightweight collaborative filtering engine.
- **Real-time Metadata**: Fetches movie posters, IMDb ratings, and plot summaries via the **OMDb API**.
- **Premium UX/UI**: A sleek, dark-mode interface featuring glassmorphism, fluid animations (Outfit font), and a responsive layout.
- **Dynamic Action**: Instant "Watch Trailer" shortcuts and personalized match scores.

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/Girikannan2107/CineNexus-AI.git
cd CineNexus-AI
```

### 2. Install Dependencies
Ensure you have Python 3.10+ installed. Then, run:
```bash
pip install -r requirements.txt
```

### 3. API Setup
The project uses the OMDb API. The current version includes a test API key. For production, please obtain your own key at [omdbapi.com](http://www.omdbapi.com/) and update `fetch_api.py`.

### 4. Train the Model
The app uses a `pandas`-based recommendation logic trained on local ratings data.
```bash
python model.py
```

### 5. Launch the Application
Start the Flask development server:
```bash
python app.py
```
Access the dashboard at: **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Data Engineering**: Pandas, Scikit-Learn
- **Frontend**: HTML5, Vanilla CSS3 (Glassmorphism), Google Fonts (Outfit)
- **External Integration**: OMDb REST API

## 📝 Project Structure

- `app.py`: Main Flask entry point and routing.
- `model.py`: Model training and persistence logic.
- `predict.py`: Inference engine for calculating user-movie match scores.
- `fetch_api.py`: External movie data fetching service.
- `templates/`: Professional HTML templates.
- `data/`: Contains `ratings.csv` for initial model training.

---

Designed with ❤️ to revolutionize movie discovery.
