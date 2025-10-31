import streamlit as st
import pandas as pd
from pymongo import MongoClient
import plotly.express as px

st.set_page_config(
    page_title="🎥 Dashboard Films",
    page_icon="🎬",
    layout="wide"
)

client = MongoClient("mongodb+srv://victormauget_db_user:8hbySSkBu59IQGVP@clustermovies.obl7tlo.mongodb.net/?appName=ClusterMovies")
db = client["filmsDB"]
collection = db["movies"]
data = list(collection.find())
df = pd.DataFrame(data)
df["year"] = pd.to_datetime(df["release_date"], errors="coerce").dt.year
df = df.dropna(subset=["year"])

st.title("🎬 Tableau de bord des films (TMDB)")

st.sidebar.header("🔍 Filtres")
years = sorted(df["year"].dropna().unique())
selected_years = st.sidebar.multiselect("Années :", years, default=years)
languages = sorted(df["language"].unique())
selected_langs = st.sidebar.multiselect("Langues :", languages, default=languages)
all_genres = sorted({g for sublist in df["genres"] for g in sublist if g})
selected_genres = st.sidebar.multiselect("Genres :", all_genres)

filtered_df = df[df["year"].isin(selected_years) & df["language"].isin(selected_langs)]
if selected_genres:
    filtered_df = filtered_df[filtered_df["genres"].apply(lambda g: any(x in g for x in selected_genres))]

st.sidebar.write(f"🎞️ {len(filtered_df)} films sélectionnés")

col1, col2, col3 = st.columns(3)
col1.metric("🎬 Nombre de films", len(filtered_df))
col2.metric("⭐ Note moyenne", round(filtered_df["rating"].mean(), 2))
col3.metric("🔥 Popularité moyenne", round(filtered_df["popularity"].mean(), 2))

st.divider()

st.subheader("📊 Nombre de films par genre")
genre_count_df = pd.Series([g for sublist in filtered_df["genres"] for g in sublist]).value_counts().reset_index()
genre_count_df.columns = ["genres", "count"]
chart1 = px.bar(genre_count_df, x="genres", y="count", title="Movie Count Distribution Across Genres")
st.plotly_chart(chart1, width="stretch")

st.subheader("⭐ Note moyenne par genre")
genre_rating_df = filtered_df.explode("genres").groupby("genres")["rating"].mean().reset_index()
chart2 = px.bar(genre_rating_df, x="rating", y="genres", orientation="h", title="Comparative Analysis of Average Ratings by Genres")
st.plotly_chart(chart2, width="stretch")

st.subheader("🌍 Répartition des langues")
lang_df = filtered_df["language"].value_counts().reset_index()
lang_df.columns = ["language", "count"]
chart3 = px.pie(lang_df, names="language", values="count", title="Distribution of Programming Languages by Count")
st.plotly_chart(chart3, width="stretch")

st.subheader("📈 Évolution des notes moyennes par année")
rating_year_df = filtered_df.groupby("year")["rating"].mean().reset_index()
chart5 = px.line(rating_year_df, x="year", y="rating", title="Trend Analysis of Average Ratings by Release Year", markers=True)
st.plotly_chart(chart5, width="stretch")

st.subheader("📈 Évolution du nombre de votes par année")
vote_year_df = filtered_df.groupby("year")["vote_count"].mean().reset_index()
chart6 = px.line(vote_year_df, x="year", y="vote_count", title="Trend Analysis of Average Vote Counts by Release Year", markers=True)
st.plotly_chart(chart6, width="stretch")

st.subheader("📊 Répartition annuelle du nombre de films par genre")
year_genre_df = filtered_df.explode("genres").groupby(["year", "genres"]).size().reset_index(name="count")
chart7 = px.bar(year_genre_df, x="count", y="year", color="genres", orientation="h", title="Yearly Distribution of Genres Count")
st.plotly_chart(chart7, width="stretch")

st.subheader("🖼️ Catalogue des films")
search_text = st.text_input("Rechercher un film (titre ou synopsis) :").lower()
catalog_df = filtered_df
if search_text:
    catalog_df = catalog_df[
        catalog_df["title"].str.lower().str.contains(search_text) |
        catalog_df["overview"].str.lower().str.contains(search_text)
    ]

if not catalog_df.empty and "poster_url" in catalog_df.columns:
    cols_per_row = 4
    for i in range(0, len(catalog_df), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, (_, row) in enumerate(catalog_df.iloc[i:i+cols_per_row].iterrows()):
            with cols[j]:
                st.image(row["poster_url"], use_container_width=True)
                st.markdown(f"**{row['title']} ({int(row['year'])})**")
                st.markdown(f"⭐ {row['rating']:.1f} | 🔥 {row['popularity']:.1f}")
                if row["genres"]:
                    st.markdown(f"🎭 {', '.join(row['genres'])}")
else:
    st.info("Aucun film disponible pour ces filtres.")
