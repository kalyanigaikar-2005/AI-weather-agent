
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
import os
import requests
import json
from litellm import completion

# Define a tool
@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers.
    Use this tool to multiply two numbers.
    """
    return a * b
@tool
def addition(c:int,d:int)->int:
    """Addition two numbers.
    use this tool to addition two numbers."""
    return c+d

@tool
def subtract(c:int,d:int)->int:
    """subtract two numbers.
    use this tool to subtract two numbers."""
    return c - d

@tool
def divide(c:int,d:int)->int:
    """divide two numbers.
    use this tool to divide two numbers."""
    return c/d

@tool
def get_weather(city: str):
    """ Gets weather , use this tool to get weather."""

    # Get city coordinates using Open-Meteo geocoding API
    geo_url = "https://geocoding-api.open-meteo.com/v1/search";

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1},
        timeout=15
    )

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return {"error": f"City {city} not found"}

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Fetch current weather
    weather_url = "https://api.open-meteo.com/v1/forecast";

    weather_response = requests.get(
        weather_url,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code"
        },
        timeout=15
    )

    weather_data = weather_response.json()
    current = weather_data["current"]

    return {
        "city": city,
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "weather_code": current["weather_code"]
    }



llm= ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key="",
    temperature=0
)

agent = create_agent(
    model=llm,
    tools=[multiply,divide,addition,subtract,get_weather],
    system_prompt="""
    you are a helpful weather assistant.
    use the weathertool whenever
    a user asks you to get todays weather.

    Explain your answer clearly."""
)

response = agent.invoke({
    "messages": [
        {"role": "user",
         "content": "What is todays weather for Mumbai?"
        }
    ]
})
print(response["messages"][-1].content[0]['text'])








