import streamlit as st
import pandas as pd
import pickle
import requests

# ----------------- TMDB POSTER FETCH -----------------
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"

def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return None
    except:
        return None

# ----------------- RECOMMENDER -----------------
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = list(enumerate(similarity[movie_index]))

    distances = [d for d in distances if d[0] != movie_index]
    movies_list = sorted(distances, reverse=True, key=lambda x: x[1])[:5]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        tmdb_id = movies.iloc[i[0]].movie_id   # ✅ REAL TMDB ID
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(tmdb_id))

    return recommended_movies, recommended_movies_posters

# ----------------- LOAD DATA -----------------
similarity = pickle.load(open('similarity.pkl',"rb"))

st.title('🎬 Movie Recommender System')

movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

option = st.selectbox("Select a movie:", movies['title'].values)

# ----------------- UI -----------------
if st.button('Show Recommendation'):
    names, posters = recommend(option)

    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            if poster:
                st.image(poster)
            else:
                st.image("https://via.placeholder.com/300x450?text=No+Poster")
