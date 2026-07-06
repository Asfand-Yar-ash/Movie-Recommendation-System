# 🎬 CineMatch AI

<div align="center">

**An AI-Powered Movie Recommendation System built using Machine Learning and Flask**

*Discover personalized movie recommendations using Collaborative Filtering (SVD) trained on the MovieLens Latest Small Dataset.*

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?style=for-the-badge&logo=flask)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-blue?style=for-the-badge)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?style=for-the-badge&logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 📖 Overview

CineMatch AI is a **Movie Recommendation System** developed as an internship project to demonstrate the complete Machine Learning workflow—from data exploration and preprocessing to model development and deployment.

The system analyzes user rating behavior from the **MovieLens Latest Small Dataset** and generates personalized movie recommendations using **Collaborative Filtering (SVD)**.

The project also includes a modern Flask web application that allows users to interact with the trained recommendation model through an intuitive interface.

---

## ✨ Features

- 🎬 Personalized movie recommendations
- 🤖 Collaborative Filtering using SVD
- 📊 Popularity-Based Recommendation
- 🎭 Content-Based Recommendation
- 📈 Model comparison using RMSE and MAE
- 🌐 Flask web application
- 🎨 Modern responsive UI
- 📂 Clean project structure
- ⚡ Fast recommendation generation

---

# 📊 Dataset

This project uses the **MovieLens Latest Small Dataset**.

| Feature | Value |
|----------|------:|
| Movies | 9,742 |
| Ratings | 100,836 |
| Users | 610 |
| Genres | 20 |

Dataset Files

- movies.csv
- ratings.csv
- tags.csv
- links.csv

---

# 🧠 Machine Learning Workflow

```
MovieLens Dataset
        │
        ▼
Exploratory Data Analysis (EDA)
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
Model Evaluation
        │
        ▼
Best Model (SVD)
        │
        ▼
Flask Web Application
```

---

# 📈 Models Implemented

| Model | Purpose |
|--------|---------|
| Popularity-Based | Baseline recommendation |
| Content-Based Filtering | Recommend similar movies using movie metadata |
| KNN Basic | Collaborative Filtering |
| KNN With Means | Improved Collaborative Filtering |
| SVD | Final selected model |
| NMF | Matrix Factorization |

---

# 📉 Evaluation

The recommendation models were evaluated using:

- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)

The **SVD model** achieved the best overall performance and was selected for deployment.

---

# 🛠️ Technologies Used

### Machine Learning

- Python
- Pandas
- NumPy
- Scikit-Learn
- Surprise
- Joblib

### Web Development

- Flask
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### External Services

- TMDb API

---

# 📂 Project Structure

```text
Movie_Recommendation_System/

│── app.py
│── requirements.txt
│── README.md
│── .env

│
├── models/
│   ├── movie_recommender.pkl
│   ├── movies.pkl
│   └── ratings.pkl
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
├── notebooks/
│   └── Movie_Recommendation_System.ipynb
│
└── data/
    ├── movies.csv
    ├── ratings.csv
    ├── links.csv
    └── tags.csv
```

---

# ⚙️ Installation

## Clone the repository

```bash
git clone https://github.com/Asfand-Yar-ash/Movie_Recommendation_System.git
```

```bash
cd Movie_Recommendation_System
```

---

## Create a virtual environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Create a `.env` file

```env
TMDB_API_KEY=YOUR_API_KEY
```

---

## Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 📦 Requirements

```text
Flask==3.0.3
pandas==2.2.2
scikit-surprise==1.1.5
joblib==1.4.2
requests==2.32.3
python-dotenv==1.2.2
```

---

# 🎯 Future Improvements

- Hybrid Recommendation System
- Cold Start Recommendation
- User Authentication
- Favorite Movies
- Watchlist
- Search by Movie
- Recommendation History
- Docker Deployment
- Cloud Deployment
- REST API

---

# 🙏 Acknowledgements

- MovieLens Dataset by GroupLens Research
- TMDb API
- Flask
- Scikit-Learn
- Surprise Library

---

# 📜 License

This project is licensed under the MIT License.

---

<div align="center">

**⭐ If you found this project useful, consider giving it a star! ⭐**

Made with ❤️ using Python, Machine Learning, and Flask.

</div>
