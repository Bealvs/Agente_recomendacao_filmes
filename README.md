# FilmPro

Agente de recomendações de filmes desenvolvido em Python. 
O **FilmPro** utiliza o modelo Gemini, busca informações na web e responde a pedidos de filmes semelhantes a um título informado.

## Funcionalidades

- Recomenda filmes similares a partir de preferências do usuário.
- Considera gênero, ação e elementos de ficção científica.
- Usa pesquisas na web para complementar as recomendações.
- Exibe respostas em Markdown.
- Inclui automaticamente a data e hora no contexto das mensagens.

## Tecnologias

- Python
- Agno
- Google Gemini
- WebSearchTools
- DuckDuckGo
- python-dotenv

## Pré-requisitos

- Python 3.10 ou superior
- Uma chave da API Google Gemini

## Instalação

1. Clone ou acesse o diretório do projeto:

```bash
cd "v1_filmePro"
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
```

No Linux ou macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto:

```env
GOOGLE_API_KEY=sua_chave_da_api_google
```

> **Importante:** não compartilhe suas chaves nem envie o arquivo `.env` para o repositório. Adicione `.env` ao `.gitignore`.

## Uso

Execute o programa:

```bash
python main.py
```

Por padrão, o agente responde à solicitação:

> "Estou procurando um filme similar a Independence Day, gosto de filmes de ficção científica com ação"

Para alterar o pedido, edite o argumento de `input` no arquivo `main.py`:

```python
movie_recomedation_agent.print_response(
    input="Sugira um filme de ficção científica com aventura",
    stream=True,
)

## Estrutura do projeto

```text
v1_filmePro/
├── .env
├── main.py
├── prompts.py
├── README.md
└── requirements.txt
```

## Observações

- O modelo configurado no projeto é `gemini-3.5-flash-lite`.
- As buscas web são realizadas pelo backend DuckDuckGo.
- As configurações e instruções específicas do agente ficam em `prompts.py`.
