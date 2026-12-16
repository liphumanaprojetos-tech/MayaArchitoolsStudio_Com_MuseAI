# Motor local do painel Maya — Qwen3.5-9B

## Decisão (2026-12-16)

O motor local do painel Maya é o **Qwen3.5-9B**, rodando offline via Ollama
em `http://localhost:11434`. Ele substitui o `llama3.1:8b` anterior.
Motivos: cabe com folga na RTX 5070 de 12 GB (~6,4 GB em Q4, sobrando
VRAM para contexto), é da família Qwen — a mais forte em tool calling
entre os modelos pequenos abertos — e é mais novo e mais capaz que o
Qwen3-8B. O DeepSeek-V4.1-Flash-1214 foi avaliado e descartado: o
download local tem 511 GB e não cabe na placa; a versão em nuvem
quebraria a regra local-primeiro do projeto.

## Instalar no PC

```powershell
ollama pull qwen3.5:9b
ollama create maya -f extensions/maya_architools/ai/Modelfile
ollama run maya
```

Depois, o painel usa o modelo `maya`. Para voltar ao modelo base sem o
prompt do Modelfile, basta trocar `DEFAULT_MODEL` em
`extensions/maya_architools/ai/local_llama.py` para `"qwen3.5:9b"`.

## Como "ensinar" o modelo

Um modelo local não aprende como um aluno: o conhecimento dele vem de
três camadas, nesta ordem:

1. **Treino do modelo** — o que o Qwen3.5 já sabe (geral, código, ferramentas).
2. **Modelfile (`ai/Modelfile`)** — o prompt de sistema com as regras de
   ouro do projeto (evidência antes de conclusão, fail-closed, local
   primeiro, trava do ripado) e o resumo do conhecimento do projeto.
   É o "caráter" fixo do Maya. Mude o Modelfile e recrie o modelo
   (`ollama create maya -f ...`) para atualizar.
3. **Contexto por conversa** — o painel envia, junto com cada pergunta,
   os trechos relevantes dos documentos do projeto. Hoje o painel só
   conversa; o próximo passo é passar as ferramentas na chamada
   (`tools` em `/api/chat`) para o modelo chamar `listar_paredes`,
   `somar_areas` etc. e ler a evidência antes de responder.

## Fontes de conhecimento do projeto

| Fonte | O que ensina |
|---|---|
| `docs/adaptacao-ingetrazo.md` | Mapa completo Ruby → Python, API de plugins, BIM, terreno |
| `docs/primeiro-ciclo.md` | Primeiro ciclo: paredes, contagem e área |
| `extensions/maya_architools/modules/*.py` | O que cada módulo faz de verdade |
| `AGENTS.md` | Regras de ouro, arquitetura, trava de materiais |
| `ai/Modelfile` | Prompt de sistema do modelo `maya` |

Quando um documento mudar, o conhecimento do modelo muda junto na
próxima conversa — sem precisar baixar nada de novo. É assim que ele
"aprende tudo que precisa saber e muito mais": mantendo os documentos
do projeto como fonte da verdade.

## Limites honestos

- O modelo pode errar ou alucinar; por isso a regra é evidência antes
  de conclusão e nunca executar ação destrutiva sem confirmação.
- Tool calling real depende do passo 3 acima (passar `tools` na chamada).
  Só trocar o modelo não ativa isso sozinho.
- Se o Qwen3.5-9B ficar curto em raciocínio longo, o plano B é o
  `qwen3:14b` (~9,3 GB, cabe apertado) — e não o DeepSeek de 511 GB.
