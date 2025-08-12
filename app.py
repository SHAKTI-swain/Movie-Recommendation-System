import pickle
import streamlit as st
import requests

# Function to fetch poster using TMDB Search API by movie title
def fetch_poster(movie_title):
    search_url = f"https://api.themoviedb.org/3/search/movie?api_key=8265bd1679663a7ea12ac168da84d2e8&query={movie_title}"
    try:
        response = requests.get(search_url, timeout=5)
        response.raise_for_status()
        data = response.json()
        if data['results']:
            poster_path = data['results'][0].get('poster_path')
            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path
    except Exception as e:
        print(f"Error fetching poster for {movie_title}: {e}")
    
    # Return a placeholder image if not found or error
    return "https://via.placeholder.com/500x750?text=No+Image"

# Function to recommend movies and fetch posters````
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        movie_title = movies.iloc[i[0]]['title']
        recommended_movie_names.append(movie_title)
        recommended_movie_posters.append(fetch_poster(movie_title))

    return recommended_movie_names, recommended_movie_posters

# Streamlit UI setup
st.set_page_config(page_title="Movie Recommender", layout="wide")
st.header('🎬 Movie Recommender System')

# Load data
movies = pickle.load(open('movie.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Movie selection
movie_list = movies['title'].values
selected_movie = st.selectbox("Type or select a movie from the dropdown", movie_list)

# Button and output
if st.button('Show Recommendation'):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie)

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(recommended_movie_names[i])
            st.image(recommended_movie_posters[i])






# 👉 Embedded CSS styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;700&display=swap');

    body {
        background-color: #0f0f0f;
        color: #ffffff;
        font-family: 'Poppins', sans-serif;
    }

    .stApp {
        background-color: #0f0f0f;
    }

    h1, h2, h3, .stHeader {
        color: #00ffe7 !important;
        text-align: center;
        font-weight: 700;
    }

    .stSelectbox > div {
        background-color: #1c1c1c !important;
        color: white !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #00ffe7, #0099ff);
        color: black;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
        transition: 0.3s ease;
        box-shadow: 0 0 10px rgba(0,255,231,0.4);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #0099ff, #00ffe7);
        transform: scale(1.05);
        box-shadow: 0 0 15px rgba(0,255,231,0.6);
    }

    .stImage > img {
        border-radius: 12px;
        box-shadow: 0px 0px 20px rgba(0, 255, 231, 0.3);
    }

    .stText {
        font-size: 16px;
        font-weight: bold;
        color: #ffffff;
        text-align: center;
    }

    .css-1kyxreq {
        background-color: #0f0f0f;
    }

    hr {
        margin-top: 50px;
        border: none;
        border-top: 1px solid #444;
    }
            



    
    </style>
""", unsafe_allow_html=True)