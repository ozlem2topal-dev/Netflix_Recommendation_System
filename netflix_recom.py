import streamlit as st
import pandas as pd
import pickle

st.title("Netflix Film Öneri")

# Veriyi yükle
df = pd.read_csv('netflixData.csv')
df = df[['Title', 'Genres']].dropna()
df.columns = ['title', 'genres']

# Modeli yükle
cosine_sim = pickle.load(open('model.pkl', 'rb'))

# Film seç
movie = st.selectbox("Film seç:", df['title'].values)

# Önerileri göster
if movie:
    idx = df[df['title'] == movie].index[0]
    sim = sorted(enumerate(cosine_sim[idx]), key=lambda x: x[1], reverse=True)[1:6]
    for i in sim:
        st.write(df.iloc[i[0]]['title'])