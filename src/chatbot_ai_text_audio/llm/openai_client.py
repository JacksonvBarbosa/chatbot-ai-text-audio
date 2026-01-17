"""
OpenAI Client (Production Ready)
===============================

Cliente OpenAI usando SDK moderno (Responses API).
- .env
- Sem execução na importação
- Retorna texto limpo
"""

from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()


def generate_response(
    prompt: str,
    system_prompt: str = "Você é um assistente útil e objetivo.",
    temperature: float = 0.7,
    max_output_tokens: int = 300,
) -> str:
    """
    Gera uma resposta textual usando a API moderna da OpenAI.
    """

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if not api_key:
        raise EnvironmentError("OPENAI_API_KEY não encontrada no .env")

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=temperature,
        max_output_tokens=max_output_tokens,
    )

    return response.output_text.strip()