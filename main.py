import asyncio
from prompts import *
from agno.agent import Agent
from agno.models.google.gemini import Gemini
from agno.tools.websearch import WebSearchTools
import os
from dotenv import load_dotenv
from models.movies import MovieRecomendation
from tools.omdb import search_movie


load_dotenv()

movie_recomedation_agent=Agent(
    name="FilmPro",
    model=Gemini(id="gemini-3.5-flash-lite",
                 api_key=os.getenv("GOOGLE_API_KEY")),
    description=description,
    instructions=instructions,
    markdown=True,
    add_datetime_to_context=True,
    tools=[WebSearchTools(backend="duckduckgo"), search_movie],
    output_schema=MovieRecomendation,
    debug_mode=True,
    debug_level=1)

async def recomedations ():
    result = await movie_recomedation_agent.arun(
        "Estou procurando um filme similar a Interestelar, gosto de filmes de ficção científica e ação",
        stream=False
    )
    if result and result.content:
        data: MovieRecomendation = result.content
        pretty_json_output = data.model_dump_json(indent = 2)
    return print(pretty_json_output)

if __name__ == "__main__":
    asyncio.run(recomedations())
