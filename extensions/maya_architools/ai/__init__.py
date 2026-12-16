# IA local — modelo Meta offline e gratuito (Ollama / llama.cpp).
#
# O IngeTrazo já tem uma camada de IA (core.ai, 8 provedores por chave de
# API) e um assistente nativo (plugins/ai_assistant.py). Esta camada é
# diferente: NÃO usa chave de API nem nuvem — fala só com o Ollama local
# (http://localhost:11434), com o modelo Llama na RTX 5070 do usuário.
# A IA opera o modelo por ferramentas (list_walls etc.) e responde com a
# evidência que volta — o padrão REA. Mutações passam por
# ai.run_transactional (um undo step, rollback total em erro).
