from typing import List
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
from langchain_tavily import tavily_search, TavilySearch
# from tavily import TavilyClient
import os

load_dotenv()

#Source class
class Source(BaseModel):
    """Schema for a source used by the agent"""
 #attribute for it
    url:str = Field(description="The URL of the source")
#agent class
class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""
    # attribute for it
    answer:str = Field(description="The agent's answer to the query")
    sources:List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

# tavily = TavilyClient()
#
# @tool
# def search(query: str) -> str:
#     """Search for information on the internet."""
#     print(f"Searching for {query}")
#     return tavily.search(query=query)


llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

tools = [TavilySearch()]


@wrap_model_call
def force_search(request, handler):
    messages = list(request.messages)

    messages.append({
        "role": "system",
        "content": "You MUST call the search tool for this 3 job post for langchain question."
    })

    request = request.override(messages=messages)
    return handler(request)


agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[force_search],
    response_format=AgentResponse
)

def main():
    print("Hello from aipythonproject!")

    result = agent.invoke({
          "messages": [
            {
                "role": "user",
                "content": "Call the search tool with query: Search for 3 job postings for an AI engineer using langchain on linkedin and list that"
            }
        ]
    })

    for message in result["messages"]:
        print("\nMessage type:", type(message).__name__)
        print("Content:", message.content)

        if hasattr(message, "tool_calls"):
            print("Tool calls:", message.tool_calls)


if __name__ == "__main__":
    main()


