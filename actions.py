import pandas as pd
import re
from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Load movie data from CSV
df = pd.read_csv("merged_df.csv")

class ActionMoviesByGenre(Action):
    def name(self) -> Text:
        return "action_movies_by_genre"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        user_message = tracker.latest_message.get("text", "").lower()

        # Load all possible genres
        genres = df['Genre'].dropna().tolist()
        possible_genres = set()
        for genre_list in genres:
            for g in genre_list.split(','):
                possible_genres.add(g.strip().lower())

        matched_genre = next((g for g in possible_genres if g in user_message), None)

        if matched_genre:
            results = df[df['Genre'].str.lower().str.contains(matched_genre)]
            if not results.empty:
                top_movies = results[['Title', 'Genre']].head(5).to_string(index=False)
                dispatcher.utter_message(text=f"Here are some {matched_genre.title()} movies:\n{top_movies}")
            else:
                dispatcher.utter_message(text=f"Sorry, I couldn't find any movies in the {matched_genre.title()} genre.")
        else:
            dispatcher.utter_message(text="Please specify a valid genre like Action, Romance, Sci-Fi, etc.")
        return []

class ActionMoviesByRating(Action):
    def name(self) -> Text:
        return "action_movies_by_rating"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        user_message = tracker.latest_message.get("text", "").lower()

        # Extract rating number from user message
        match = re.search(r'\b(\d+(\.\d+)?)\b', user_message)
        if match:
            rating_value = float(match.group(1))

            if "below" in user_message or "less than" in user_message or "<" in user_message:
                results = df[df['IMDB_Rating'] < rating_value]
                message = f"Here are some movies with IMDB rating below {rating_value}:"
            else:
                results = df[df['IMDB_Rating'] >= rating_value]
                message = f"Here are some movies with IMDB rating over {rating_value}:"

            if not results.empty:
                top_movies = results[['Title', 'IMDB_Rating']].sort_values(by='IMDB_Rating', ascending=False).head(5).to_string(index=False)
                dispatcher.utter_message(text=f"{message}\n{top_movies}")
            else:
                dispatcher.utter_message(text=f"No movies found with your specified rating condition.")
        else:
            dispatcher.utter_message(text="Please provide a valid rating like 8, 7.5 etc.")
        return []


class ActionMoviesByDescription(Action):
    def name(self) -> Text:
        return "action_movies_by_description"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        user_message = tracker.latest_message.get("text", "").lower()

        # Remove common phrases
        keyword = user_message.replace("show me movies", "").replace("about", "").replace("related to", "").strip()

        if keyword:
            results = df[df['Description'].str.contains(keyword, case=False, na=False)]
            if not results.empty:
                top_movies = results[['Title', 'Description']].head(3).to_string(index=False)
                dispatcher.utter_message(text=f"Here are some movies related to '{keyword}':\n{top_movies}")
            else:
                dispatcher.utter_message(text=f"No movies found with description containing '{keyword}'.")
        else:
            dispatcher.utter_message(text="Please provide a keyword to search in the description.")
        return []

class ActionMoviesByTitle(Action):
    def name(self) -> Text:
        return "action_movies_by_title"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        user_message = tracker.latest_message.get("text", "").lower()

        matched_row = df[df['Title'].str.lower().str.contains(user_message)].head(1)

        if not matched_row.empty:
            row = matched_row.iloc[0]
            info = (
                f"Title: {row['Title']}\n"
                f"IMDB Rating: {row['IMDB_Rating']}\n"
                f"FA Rating: {row['FA_Rating']}\n"
                f"Genre: {row['Genre']}\n"
                f"Duration: {row['Duration']}\n"
                f"Description: {row['Description']}"
            )
            dispatcher.utter_message(text=info)
        else:
            dispatcher.utter_message(text=f"Couldn't find a movie that matches your message.")
        return []
