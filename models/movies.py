from pydantic import BaseModel, Field
from typing import Optional

class Cast(BaseModel):
    """"Informações sobre membro do elenco"""
    name: str = Field(...,description="Nome do ator/atriz")
    character:Optional[str] = Field(None,description="Nome do personagem interpretado")

class Movie(BaseModel):
    """Modelo estruturado para dados de filme"""
    title: str = Field(...,description="Título do filme")
    release_year: int = Field(...,description="Ano de lançamento")
    director: str = Field(...,description="Diretor principal do filme")
    genres: list[str] = Field(...,description="Gênero e subgêneros")
    imdb_rating: float = Field(...,description="Classificação imdb (foco em 7.5+)")
    duration_minutes: int = Field(...,description="Duração do filme em minutos")
    primary_language: str = Field(...,description="Idioma principalfilme")
    synopsis: str = Field(...,description="Sinopse breve e envolvente")
    age_rating: str = Field(...,description="Classificação etária(ex:Livre para todos os públicos, 14+, 16+)")
    content_warnings: Optional[list[str]] = Field(None,description="Título do filme")
    cast: list[Cast] = Field(default_factory=list,description="Elenco notável")
    poster_url: Optional[str] = Field(None,description="URL do pôster")
    streaming_plataforms: Optional[list[str]] = Field(None,description="Plataformas de streaming")
    recomendation_reason: str = Field(...,description="Razão da recomendação")

class MovieRecomendation(BaseModel):
    """Resposta estruturada com múltiplas recomendações"""
    movies: list[Movie] = Field(...,description="Lista de filmes recomendados (mínimo 5)")
    total_recommendations: int = Field(...,description="Quantidade de filmes recomendados")