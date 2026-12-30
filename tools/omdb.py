import os
from dotenv import load_dotenv
import aiohttp 

load_dotenv()

async def search_movie(title:str):
    api_key=os.getenv("OMDB_API_KEY")