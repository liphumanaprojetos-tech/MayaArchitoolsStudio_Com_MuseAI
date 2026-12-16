// Adaptador do modelo Meta local (Ollama / llama.cpp).
// Fala apenas com http://localhost — nenhuma nuvem, nenhuma chave de API.
// O modelo é escolhido por configuração local (ex.: llama3.1, via Ollama).

export interface LocalModelConfig {
  baseUrl: string; // ex.: http://localhost:11434
  model: string; // ex.: llama3.1:8b
}

export const defaultConfig: LocalModelConfig = {
  baseUrl: "http://localhost:11434",
  model: "llama3.1:8b",
};

export async function chat(
  config: LocalModelConfig,
  messages: { role: string; content: string }[],
): Promise<string> {
  const res = await fetch(`${config.baseUrl}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ model: config.model, messages, stream: false }),
  });
  if (!res.ok) throw new Error(`modelo local indisponível (${res.status})`);
  const data = (await res.json()) as { message?: { content?: string } };
  return data.message?.content ?? "";
}
