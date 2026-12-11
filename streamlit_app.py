import pandas as pd
import streamlit as st

st.title("Steam Game Finder")
st.write("Find Steam games that match your favorite genres and your budget.")

games = pd.read_csv("steam.csv")

st.subheader("Find a Game")
st.caption("Steam data from 2019. Prices are in British pounds (£).")

game_genres = games["genres"].fillna("").str.split(";")
genre_options = sorted(genre for genre in game_genres.explode().unique() if genre)

selected_genre = st.selectbox("Game genre", ["All genres"] + genre_options)
budget = st.number_input("Maximum price (£)", min_value=0.0, value=20.0, step=1.0)

matches = games["price"] <= budget
if selected_genre != "All genres":
    matches = matches & game_genres.map(lambda genres: selected_genre in genres)

filtered_games = games.loc[matches].copy()
st.write(f"Matching games: {len(filtered_games):,}")

filtered_games["Reviews"] = (
    filtered_games["positive_ratings"] + filtered_games["negative_ratings"]
)
ranked_games = filtered_games.loc[filtered_games["Reviews"] >= 100].copy()

st.subheader("Top-Rated Games")
st.caption(f"{len(ranked_games):,} matching games have at least 100 reviews.")

if ranked_games.empty:
    st.info("No games qualify for this ranking. Try another genre or a higher budget.")
else:
    ranked_games["Positive (%)"] = (
        100 * ranked_games["positive_ratings"] / ranked_games["Reviews"]
    )
    ranked_games = ranked_games.sort_values(
        ["Positive (%)", "Reviews"], ascending=[False, False]
    )
    top_games = ranked_games.head(10)[["name", "price", "Reviews", "Positive (%)"]]
    top_games = top_games.rename(columns={"name": "Game", "price": "Price (£)"})
    st.dataframe(top_games.round(2), hide_index=True)

    st.subheader("Compare Two Games")

if len(ranked_games) < 2:
    st.info("Try another genre or a higher budget to compare two games.")
else:
    choices = ranked_games.set_index("appid")
    game_ids = choices.index.tolist()

    selected_ids = st.multiselect(
        "Choose two games from the ranking",
        options=game_ids,
        default=game_ids[:2],
        format_func=lambda appid: f"{choices.at[appid, 'name']} ({appid})",
        max_selections=2,
    )

    if len(selected_ids) == 2:
        for column, appid in zip(st.columns(2), selected_ids):
            game = choices.loc[appid]
            with column:
                st.subheader(game["name"])
                st.metric("Price", f"£{game['price']:.2f}")
                st.metric("Positive reviews", f"{game['Positive (%)']:.2f}%")
                st.metric("Total reviews", f"{game['Reviews']:,}")
    else:
        st.info("Select two games to see them side by side.")