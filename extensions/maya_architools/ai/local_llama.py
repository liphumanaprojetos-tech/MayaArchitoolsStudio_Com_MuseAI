# Cliente do modelo Meta local (Ollama). Somente stdlib, só localhost.
# Nenhuma chave de API, nenhuma rede externa.

import json
import urllib.request

DEFAULT_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.1:8b"

SYSTEM_PROMPT = (
    "Você é o assistente Maya ArchiTools dentro do IngeTrazo. "
    "Fale português brasileiro, claro e direto. "
    "Nunca adivinhe dados do modelo: use as ferramentas, leia a evidência "
    "e responda com o resultado e o que não foi verificado. "
    "Nunca execute ação destrutiva sem confirmação do usuário."
)


def chat(base_url=DEFAULT_BASE_URL, model=DEFAULT_MODEL, messages=None):
    """Uma conversa com o Llama local. Devolve o texto da resposta."""
    payload = json.dumps(
        {
            "model": model,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}]
            + list(messages or []),
            "stream": False,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            data = json.loads(response.read().decode("utf-8"))
    except OSError as exc:
        raise RuntimeError(
            "Modelo local indisponível. Verifique se o Ollama está rodando "
            f"em {base_url} com o modelo {model}."
        ) from exc
    return (data.get("message") or {}).get("content", "")
