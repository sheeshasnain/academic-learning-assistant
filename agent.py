from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from rag import initialize_rag
from tools import (
    calculator,
    weather,
    news,
    wikipedia_search,
    pdf_search,
    set_retriever
)

load_dotenv()


def create_my_agent(pdf_path=None):

    if pdf_path:
        retriever = initialize_rag(pdf_path)
        set_retriever(retriever)

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    tools = [
        calculator,
        weather,
        news,
        wikipedia_search,
        pdf_search
    ]

    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=
        """
        You are a helpful AI assistant.

        You have access to the following tools:
        - calculator
        - weather
        - news
        - wikipedia_search
        - pdf_search

        Use tools whenever they help answer the user's question.

        Guidelines:
        - Use calculator for mathematical calculations.
        - Use weather for weather-related questions.
        - Use news for current events and recent news.
        - Use wikipedia_search for factual knowledge, concepts, people, places, and explanations.
        - Use pdf_search when the answer may be found in an uploaded PDF.
        - Never invent tool names.
        - Only use the tools that are provided.
        """
    )


if __name__ == "__main__":

    agent = create_my_agent(
        "upload/Ashby - How to Write a Paper.pdf"
    )

    query = input("Ask a question: ")

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": query
                }
            ]
        }
    )

    print(response["messages"][-1].content)