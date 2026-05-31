from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import sys
load_dotenv()

import asyncio

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command": sys.executable,
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather":{
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            }
        }
    )


    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3-32b")
    agent = create_agent(model, tools)

    math_response = await agent.ainvoke({"messages": [("user", "What is (3+5) x 12?")]})
    print(math_response["messages"][-1].content)

    weather_response = await agent.ainvoke({"messages": [("user", "What is the weather in Tokyo?")]})
    print(weather_response["messages"][-1].content)

asyncio.run(main())