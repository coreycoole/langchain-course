import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

from tavily import TavilyClient
from langchain_tavily import TavilySearch

load_dotenv()

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searches over the internet
    Args:
        query: The search query to look up on the web
    Returns:
        The search results as a string
    """
    
    print(f"Searching the web for {query}")
    return tavily.search(query=query, limit=3)

llm = ChatOpenAI(model="gpt-4o", temperature=0)
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="search for 3 job postings for ai engineer using langchain in phoenix, az on linkedin and list their details")})
    print(result)


if __name__ == "__main__":
    main()
