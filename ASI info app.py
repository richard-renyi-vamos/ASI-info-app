import requests
import json
from bs4 import BeautifulSoup

# --- Configuration ---
# Get your free API key from https://newsapi.org/
NEWS_API_KEY = 'YOUR_NEWS_API_KEY' 
NEWS_API_URL = 'https://newsapi.org/v2/everything'
WIKIPEDIA_API_URL = 'https://en.wikipedia.org/w/api.php'
APP_NAME = "Prometheus"

# --- Core Functions ---

def fetch_wikipedia_summary(query: str) -> str:
    """Fetches the introductory summary of a Wikipedia article."""
    params = {
        "action": "query",
        "format": "json",
        "prop": "extracts",
        "exintro": True,
        "explaintext": True,
        "redirects": 1,
        "titles": query
    }
    try:
        response = requests.get(WIKIPEDIA_API_URL, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        page = next(iter(data['query']['pages'].values()))
        
        if 'extract' in page and page['extract']:
            # Clean up the text a bit
            summary = page['extract'].strip()
            # Use BeautifulSoup to decode any HTML entities that might remain
            return BeautifulSoup(summary, "html.parser").get_text()
        else:
            return "No foundational data found in the knowledge base."
            
    except requests.exceptions.RequestException as e:
        return f"Error accessing knowledge base: {e}"
    except Exception:
        return "Could not parse the data from the knowledge base."


def fetch_latest_news(query: str) -> list:
    """Fetches the top 3 recent news articles related to a query."""
    if not NEWS_API_KEY or NEWS_API_KEY == 'YOUR_NEWS_API_KEY':
        return [] # Return empty list if API key is not set

    params = {
        'q': query,
        'pageSize': 3,
        'sortBy': 'publishedAt',
        'apiKey': NEWS_API_KEY,
        'language': 'en'
    }
    try:
        response = requests.get(NEWS_API_URL, params=params)
        response.raise_for_status()
        articles = response.json().get('articles', [])
        return [f"- {a['title']} ({a['source']['name']})" for a in articles]
        
    except requests.exceptions.RequestException as e:
        print(f"\n[Warning: Could not fetch news data. Error: {e}]")
        return []
    except Exception:
        print("\n[Warning: Could not parse news data.]")
        return []

def synthesize_and_display(query: str):
    """Fetches data, synthesizes it, and displays the result."""
    print(f"\n>>> Analyzing query: '{query}'...")
    print(">>> Accessing knowledge base and real-time data streams...")

    # Fetch data from sources
    wiki_summary = fetch_wikipedia_summary(query)
    news_headlines = fetch_latest_news(query)

    # Display results
    print("\n" + "="*50)
    print(f"**Analysis for: {query.upper()}**")
    print("="*50)

    print("\n## Foundational Knowledge (from Wikipedia)")
    print("-" * 35)
    print(wiki_summary)
    
    if news_headlines:
        print("\n## Real-Time Data (Latest News)")
        print("-" * 35)
        for headline in news_headlines:
            print(headline)
    else:
        print("\n## Real-Time Data (Latest News)")
        print("-" * 35)
        print("No recent significant events found or news API key is missing.")
        
    print("\n" + "="*50)


# --- Main Application Loop ---

def main():
    """Main function to run the AI info app."""
    print(f"--- {APP_NAME}: Artificial Intelligence Information System ---")
    print("Enter a topic to research, or type 'exit' to quit.")
    
    while True:
        user_query = input("\n[User Query]> ")
        if user_query.lower() == 'exit':
            print(f"--- {APP_NAME} shutting down. ---")
            break
        if user_query:
            synthesize_and_display(user_query)
        else:
            print("Please enter a valid query.")

if __name__ == "__main__":
    main()
