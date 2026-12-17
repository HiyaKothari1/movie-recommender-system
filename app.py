import streamlit as st
import pickle

movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(movie):
    idx = movies[movies['title'] == movie].index[0]
    distances = similarity[idx].astype('float32')
    top = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]
    return [movies.iloc[i[0]].title for i in top]

st.title('Movie Recommender System')

selected = st.selectbox('Select a movie', movies['title'].values)

if st.button('Recommend'):
    for name in recommend(selected):
        st.write(name)