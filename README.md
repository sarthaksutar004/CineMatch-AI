# CineMatch AI 🎬
### Smart Movie Recommendation System

CineMatch AI is a machine learning-based movie recommendation system that suggests movies based on content similarity and user rating patterns.

The application combines multiple recommendation techniques to provide relevant movie suggestions through a modern, user-friendly interface.

## ✨ Features

- **Content-Based Filtering:** Recommends movies with similar genres and titles using TF-IDF and cosine similarity.
- **Collaborative Filtering:** Uses user rating patterns to identify movies with similar audience preferences.
- **Hybrid Recommendation:** Combines content-based and collaborative filtering for balanced recommendations.
- **MovieLens Dataset:** Uses real-world movie and user rating data.
- **Interactive Web Interface:** Clean, responsive interface for exploring recommendations.

## 🧠 Machine Learning Concepts

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | TF-IDF and cosine similarity |
| SciPy | Sparse matrix operations |
| Flask | Web application backend |
| HTML & CSS | User interface |

## ⚙️ Recommendation Algorithms

**1. Content-Based Filtering**

Uses TF-IDF vectorization on movie titles and genres to represent movies as numerical feature vectors. Cosine similarity identifies movies with similar content.

**2. Collaborative Filtering**

Uses the MovieLens user-rating matrix to calculate similarity between movies based on user rating patterns.

**3. Hybrid Recommendation**

Combines content-based and collaborative recommendation scores to generate suggestions using both movie characteristics and audience preferences.

## 📂 Project Structure

```text
SmartMovieRecommender/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── data/
│   ├── movies.csv
│   └── ratings.csv
└── README.md
```

## 🚀 Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SmartMovieRecommender
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install flask pandas numpy scipy scikit-learn
```

**5. Run the application**

```bash
python app.py
```

Open the local URL displayed in your terminal.

## 📊 Dataset

This project uses the MovieLens Small dataset provided by GroupLens Research.

Dataset: https://grouplens.org/datasets/movielens/latest/

The dataset contains movie information, genres, user IDs, and ratings.

## 🎯 Project Objective

The objective of CineMatch AI is to demonstrate practical implementation of machine learning concepts in a real-world recommendation system.

The project explores content-based filtering, collaborative filtering, similarity calculations, and hybrid recommendation techniques.

## 👨‍💻 Author

Developed as a personal machine learning project.