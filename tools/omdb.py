import os
from typing import Any
from dotenv import load_dotenv
import aiohttp

load_dotenv()

OMDB_URL = "https://www.omdbapi.com/"


async def search_movie(title: str) -> dict[str, Any] | str:
    """Busca dados de um filme na OMDb API pelo título."""
    api_key = os.getenv("OMDB_API_KEY")
    if not api_key:
        raise ValueError("OMDB_API_KEY não configurada!")

    params = {
        "apikey": api_key,
        "t": title,
        "type": "movie",
        "plot": "full",
        "v": "1",
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                OMDB_URL, params=params, timeout=aiohttp.ClientTimeout(total=15)
            ) as response:
                if response.status != 200:
                    return {"erro": f"Erro ao buscar filme. Status {response.status}"}
                data = await response.json()
                if data.get("Response") == "False":
                    return {"erro": data.get("Error", "Filme não encontrado")}
                return data
    except Exception as e:
        return {"erro": f"Falha na requisição à OMDb: {e}"}
