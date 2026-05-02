
from dotenv import load_dotenv
from typing import List
from pydantic import BaseModel, Field

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
# from langchain_ollama import ChatOllama
# from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
# from tavily import TavilyClient
from langchain_tavily import TavilySearch


# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Use this tool to search over the internet
#     Input must be a plain string query.
#     Args:
#         query: The query to search for
#     Returns:
#         The search result
#     """
#     print(f"Searching for {query}")
#     # return tavily.search(query=query)
#     # return "Tokyo weather is sunny"

#     result = tavily.search(query=query)

#     # Return clean string (IMPORTANT)
#     return result.get("answer", str(result))

# @tool
# def search(query: str) -> str:
#     """
#     Use this tool ONLY to search the internet.

#     You MUST call this tool using valid JSON format:
#     {
#         "name": "search",
#         "arguments": {
#             "query": "your query here"
#         }
#     }

#     Do NOT use XML, HTML, or any other format.
#     Input must be a plain string query.
#     """
#     result = tavily.search(query=query)
#     return result.get("answer", str(result))

# llm = ChatOpenAI()
# llm = ChatOllama(model="gemma3:270m")

class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="Thr agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generate the answer"
    )

llm = ChatGroq(model="llama-3.3-70b-versatile",  temperature=0)#"llama-3.1-8b-instant"
tools = [TavilySearch()] #search
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    msg = "Search 3 AI Engineering jobs on linkedin either remote or in delhi, gurgaon and noida and share deatils"
    result = agent.invoke({"messages": HumanMessage(content=msg)})
    print(result)

if __name__ == "__main__":
    main()
