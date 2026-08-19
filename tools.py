import os
import requests
import wikipedia
from langchain.tools import tool
from dotenv import load_dotenv
from rag import initialize_rag, search_pdf
from wikipedia.exceptions import DisambiguationError, PageError


retriever = None
load_dotenv()

def set_retriever(r):
    global retriever
    retriever = r

@tool
def calculator(expression: str) -> str:
    """
    Evaluate mathematical expressions.
    """

    try:
        return str(eval(expression))

    except Exception as e:
        return str(e)


@tool
def weather(city: str) -> str:
    """Get current weather information for a city."""

    api_key = os.getenv("WEATHER_API_KEY")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)

    return response.text

@tool
def news(topic: str) -> str:
    """
    Use this tool to retrieve the latest news, recent events,
    current affairs, breaking stories, and trending updates
    about a topic, person, company, country, technology,
    sports team, organization, or event.
    """

    api_key = os.getenv("NEWS_API_KEY")

    url = (
        f"https://newsapi.org/v2/everything"
        f"?q={topic}&apiKey={api_key}"
    )

    response = requests.get(url)
    data = response.json()

    articles = data.get("articles", [])[:3]

    if not articles:
        return "No news found."

    result = []

    for article in articles:
        title = article.get("title", "")
        source = article.get("source", {}).get("name", "")
        result.append(
            f"Title: {title}\nSource: {source}"
        )

    return "\n\n".join(result)



@tool
def wikipedia_search(query: str) -> str:
    """
    Use this tool for general knowledge questions,
    definitions, explanations, historical facts,
    people, places, technologies, and concepts.
    Search Wikipedia and return a summary.
    """

    print(f"Wikipedia Query: {query}")

    try:
        return wikipedia.summary(query, sentences=2)

    except DisambiguationError as e:
        return f"Multiple results found. Try one of these: {e.options[:5]}"

    except PageError:
        return f"No Wikipedia page found for: {query}"

    except Exception as e:
        return f"Wikipedia Error: {str(e)}"

    
@tool
def pdf_search(query: str) -> str:
    """
    Use this tool to retrieve information from the uploaded PDF.
    Input should be a question about the PDF contents.
    The tool returns relevant text passages from the document.
    """
    
    print(f"PDF TOOL CALLED: {query}")

    global retriever

    if retriever is None:
        return "No PDF has been loaded."

    return search_pdf(query, retriever)