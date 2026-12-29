from prompts import *
from agno.agent import Agent
from agno.models.google.gemini import Gemini
from agno.tools.websearch import WebSearchTools
import os
from dotenv import load_dotenv

load_dotenv()

movie_recomedation_agent=Agent(
    name="FilmPro",
    model=Gemini(id="gemini-3.5-flash-lite",
                 api_key=os.getenv("GOOGLE_API_KEY")),
    description=description,
    instructions=instructions,
    markdown=True,
    add_datetime_to_context=True,
    tools=[WebSearchTools(backend="duckduckgo")]

)

if __name__ == "__main__":
    movie_recomedation_agent.print_response(input="Estou procurando um filme similar a Indepedence Day, gosto de filmes de ficção científica com ação", stream=True)
