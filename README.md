<div align="center">

# 🎬 Movie Recommendation System

### An AI-Powered Movie Recommendation System using Machine Learning and Flask

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)](https://scikit-learn.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap)](https://getbootstrap.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-blue?logo=pandas)](https://pandas.pydata.org/)

A complete end-to-end Movie Recommendation System built as part of my AI Engineering Internship. The project follows the complete Machine Learning workflow—from data exploration and preprocessing to model training, evaluation, and deployment through a modern Flask web application.

</div>

---

# 📖 Project Overview

Recommendation systems have become an essential part of modern streaming platforms such as **Netflix, Amazon Prime Video, Disney+, Spotify, and YouTube**.

The objective of this project is to build an intelligent Movie Recommendation System capable of suggesting movies based on user preferences using Machine Learning techniques.

The project includes:

- Exploratory Data Analysis (EDA)
- Data Cleaning & Preprocessing
- Multiple Recommendation Algorithms
- Model Evaluation & Comparison
- Model Deployment using Flask
- Modern Responsive User Interface

---

# ✨ Features

## Machine Learning

- 📊 Exploratory Data Analysis
- 🧹 Data Cleaning & Preprocessing
- ⭐ Popularity-Based Recommendation
- 🎯 Content-Based Recommendation
- 🤝 Collaborative Filtering
- 🧠 SVD Matrix Factorization
- 📈 Model Evaluation using RMSE & MAE
- 💾 Trained Model Serialization using Joblib

---

## Web Application

- 🌙 Modern Dark Theme
- 📱 Responsive Bootstrap 5 Design
- 🎬 Personalized Movie Recommendations
- 👤 User ID Based Recommendations
- 📊 Dataset Statistics Dashboard
- 📖 About Project Page
- 🎨 Interactive Movie Cards
- 🔄 New Recommendation Search

---

# 🧠 Machine Learning Workflow

```
MovieLens Dataset
        │
        ▼
Data Exploration
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Popularity-Based Model
        │
        ▼
Content-Based Filtering
        │
        ▼
Collaborative Filtering
        │
        ▼
Model Comparison
        │
        ▼
Best Model Selection (SVD)
        │
        ▼
Save Trained Model
        │
        ▼
Flask Web Application
```

---

# 📂 Dataset

This project uses the **MovieLens Latest Small Dataset**.

Dataset Statistics

| Category | Count |
|----------|-------:|
| Movies | 9,742 |
| Ratings | 100,836 |
| Users | 610 |
| Tags | 3,683 |

Dataset contains:

- Movie Titles
- Genres
- User Ratings
- Movie Tags
- IMDb IDs
- TMDb IDs

---

# 🤖 Recommendation Algorithms

## 1️⃣ Popularity-Based Recommendation

Recommends highly rated and frequently rated movies.

**Advantages**

- Simple
- Fast
- Good baseline

---

## 2️⃣ Content-Based Filtering

Recommends movies based on movie features such as genres.

Uses:

- TF-IDF Vectorization
- Cosine Similarity

---

## 3️⃣ Collaborative Filtering

Learns user preferences from historical ratings.

Models evaluated:

- KNN Basic
- KNN With Means
- SVD
- NMF

---

## 🏆 Final Model

After comparing multiple algorithms, **SVD (Singular Value Decomposition)** achieved the best performance and was selected as the final recommendation model.

---

# 📊 Model Evaluation

Evaluation Metrics

- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)

The models were compared to identify the most accurate recommendation algorithm before deployment.

---

# 🖥️ Web Application

The trained model is integrated into a Flask web application that allows users to generate personalized movie recommendations.

### Pages

- 🏠 Home
- 🎬 Recommendations
- ℹ️ About

---

# 📸 Screenshots

## Home Page

> *(Add screenshot here)*

```
images/home.png
```

---

## Recommendation Page

> *(Add screenshot here)*

```
images/recommendations.png
```

---

## About Page

> *(Add screenshot here)*

```
images/about.png
```

---

# 📁 Project Structure

```text
Movie-Recommendation-System/

│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── movie_recommender.pkl
│   ├── movies.pkl
│   └── ratings.pkl
│
├── notebooks/
│   └── Movie_Recommendation_System.ipynb
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── recommendations.html
│   └── about.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── dataset/
    ├── movies.csv
    ├── ratings.csv
    ├── links.csv
    └── tags.csv
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/movie-recommendation-system.git
```

Move into the project

```bash
cd movie-recommendation-system
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Flask application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 🛠 Technologies Used

### Programming

- Python

### Machine Learning

- Scikit-Learn
- Surprise
- Pandas
- NumPy

### Visualization

- Matplotlib
- Seaborn

### Backend

- Flask

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Utilities

- Joblib

---

# 🚀 Future Improvements

Potential enhancements include:

- Hybrid Recommendation System
- Cold-Start User Strategy
- Movie Search
- Movie Details Page
- User Authentication
- User Profiles
- Watchlist
- Favorite Movies
- TMDb Integration for Posters & Descriptions
- Docker Deployment
- Cloud Deployment

---

# 📚 What I Learned

During this project, I gained practical experience in:

- Recommendation Systems
- Data Preprocessing
- Feature Engineering
- Collaborative Filtering
- Matrix Factorization
- Model Evaluation
- Flask Development
- Machine Learning Deployment
- Git & GitHub

---

# 🙏 Acknowledgements

- MovieLens Dataset (GroupLens Research)
- Scikit-Learn
- Surprise Library
- Flask Framework

---

# 📄 License

This project is developed for educational and internship purposes.

---

<div align="center">

### ⭐ If you found this project interesting, consider giving it a star!

Made with ❤️ using Python, Machine Learning, and Flask.

</div>
