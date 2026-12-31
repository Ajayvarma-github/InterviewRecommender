# Personalized Interview Question Recommender
Quizzes you, finds weak topics and recommends questions.

## Structure
- backend/preprocessing.py: cleans the dataset
- backend/algorithm.py: KMeans clustering, Ridge regression, KNN
- backend/backend.py: API routes (/quiz, /topics, /recommend)
- backend/app.py: starts the server
- frontend/: index.html, style.css, script.js
- dataset/: Software_Questions.csv (cleaned copy is created on first run)

## Run (VS Code terminal, Windows)
    python -m venv venv
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    venv\Scripts\activate
    pip install -r requirements.txt
    python backend/app.py

Open http://127.0.0.1:8000. Stop with Ctrl + C.
Mac/Linux: skip Set-ExecutionPolicy and use `source venv/bin/activate`.
