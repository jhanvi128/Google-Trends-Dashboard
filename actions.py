from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import requests

def fetch_google_trends_data(query):
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_trends",
        "q": query
    }
    response = requests.get(url, params=params)
    return response.json()

class ActionFetchTrends(Action):
    def name(self) -> str:
        return "action_fetch_trends"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: dict) -> list:
        query = tracker.get_slot("query")
        trends = fetch_google_trends_data(query)
        dispatcher.utter_message(text=f"Here are the latest trends based on your query: {trends}")
        return []
