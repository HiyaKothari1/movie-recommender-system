import streamlit as st
import pickle
import requests

movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

@st.cache_data
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}"
        r = requests.get(url, params={"api_key": st.secrets["TMDB_API_KEY"]}, timeout=10)
        path = r.json().get("poster_path")
        if path:
            return "https://image.tmdb.org/t/p/w500" + path
    except Exception:
        pass
    return None

def recommend(movie):
    idx = movies[movies['title'] == movie].index[0]
    distances = similarity[idx].astype('float32')
    top = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]
    names, posters = [], []
    for i in top:
        names.append(movies.iloc[i[0]].title)
        posters.append(fetch_poster(movies.iloc[i[0]].movie_id))
    return names, posters

st.title('Movie Recommender System')

selected = st.selectbox('Select a movie', movies['title'].values)

if st.button('Recommend'):
    names, posters = recommend(selected)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.caption(name)
            if poster:
                st.image(poster)
            else:
                st.write("No poster")