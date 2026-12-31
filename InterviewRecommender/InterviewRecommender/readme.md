# Personalized Interview Question Recommender

## Project Overview

The Personalized Interview Question Recommender is a Machine Learning-based application that recommends interview questions according to candidates' weak topics and performance.

It helps students prepare for technical interviews by identifying knowledge gaps and providing targeted interview questions.

## Objectives

- Identify candidates' weak topics.
- Recommend relevant interview questions.
- Analyze candidate performance.
- Improve technical interview preparation.
- Provide personalized learning recommendations.

## Technologies Used

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Pandas
- NumPy
- Scikit-learn
- Machine Learning

## Machine Learning Algorithms

1. **K-Nearest Neighbors (KNN):** Identifies similar topics or performance patterns for recommendations.
2. **Clustering:** Groups similar topics and questions.
3. **Regression:** Predicts candidate performance based on available data.

## Project Structure

```text
InterviewRecommender/
│
├── backend/
│   ├── algorithm.py
│   ├── app.py
│   ├── backend.py
│   └── preprocessing.py
│
├── dataset/
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── README.md
└── requirements.txt
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Ajayvarma-github/InterviewRecommender.git
```

2. Navigate to the project directory:

```bash
cd InterviewRecommender
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the FastAPI application (after configuring the backend imports):

```bash
uvicorn backend.app:app --reload
```

5. Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Application Workflow

1. Load the interview question dataset.
2. Preprocess the dataset.
3. Apply Machine Learning algorithms.
4. Analyze weak topics.
5. Generate personalized interview question recommendations.
6. Display recommendations through the frontend.

## Future Enhancements

- User authentication.
- Difficulty-based recommendations.
- Candidate performance dashboard.
- AI-powered interview feedback.
- Progress tracking.

## Author

**Gadiraju Ajay Varma**

GitHub: https://github.com/Ajayvarma-github

---

⭐ If you find this project useful, feel free to explore the repository.
