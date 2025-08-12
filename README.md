
# 🎬 Movie Recommender System

A **Streamlit web app** that recommends movies based on similarity and fetches their posters from **The Movie Database (TMDb)** API.
It uses precomputed similarity data to suggest top 5 similar movies for any given title.

## 🚀 Features

* **Search or Select** any movie from the dataset.
* **Get Top 5 Recommendations** instantly.
* **Poster Fetching** using TMDb API.
* **Modern UI** with custom CSS styling.
* **Fallback Placeholder Image** if no poster is found.

## 📂 Project Structure

```
.
├── movie.pkl          # Pickled DataFrame containing movie data
├── similarity.pkl     # Pickled similarity matrix
├── app.py             # Main Streamlit app code
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/movie-recommender.git
   cd movie-recommender
   ```
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
3. Add your **TMDb API key** in the `fetch_poster()` function.

## ▶️ Usage

Run the app with:

```bash
streamlit run app.py
```

Then open your browser at **[http://localhost:8501](http://localhost:8501)**.

## 🛠 Requirements

* **Python 3.8+**
* **Libraries:**

  * `streamlit`
  * `requests`
  * `pandas`
  * `pickle`

Install via:

```bash
pip install streamlit requests pandas
```
