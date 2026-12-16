# MayaArchitoolsStudio_Com_MuseAI

Painel de administração + IA local (Meta, offline e gratuita) para o fluxo de arquitetura no SketchUp — inspirado na arquitetura do REA (Reverse Engineer Anything), mas construído do zero para este projeto.

**Ideia central (o "truque" do REA):** a IA não adivinha. Ela chama ferramentas locais, lê a evidência que volta e só então responde ou executa. Tudo roda no PC do usuário; nada vai para a nuvem.

## Arquitetura

```
┌─────────────────┐     HTTP local      ┌──────────────────────┐
│  SketchUp (Ruby)│ ◄────────────────► │  Servidor local (TS) │
│  Painel Admin   │   ferramentas       │  • tools do modelo   │
│  (HTML / CEF)   │                     │  • bridge Ollama     │
└─────────────────┘                     │  • skills / prompts  │
                                        └──────────┬───────────┘
                                                   │ llama.cpp / Ollama
                                        ┌──────────▼───────────┐
                                        │  Modelo Meta local   │
                                        │  (Llama, offline)    │
                                        └──────────────────────┘
```

## Estrutura

| Pasta | O quê |
|---|---|
| `.agents/skills/architools-admin-ai/` | Skill do agente: fluxo obrigatório observar → ferramenta → evidência → responder |
| `src/server/` | Servidor local (TypeScript): catálogo de ferramentas, sessão, evidência |
| `src/bridge/ollama/` | Adaptador do modelo Meta local (Ollama / llama.cpp) |
| `src/sketchup/` | Loader Ruby + comandos do plugin SketchUp |
| `src/ui/` | Painel Admin em HTML (CEF) |
| `docs/` | Guias: instalação, primeiro ciclo, ferramentas |
| `scripts/` | Setup, build, auditoria |
| `tests/` | Testes das ferramentas (sem SketchUp) |
| `examples/` | Primeiro ciclo: listar paredes e somar áreas |

## Primeiro ciclo (para aprender o padrão)

> "Liste todas as paredes do modelo e me diga a área total."

1. A IA chama `model.list_walls`.
2. O servidor executa no SketchUp e devolve a lista com evidência.
3. A IA soma, responde com o número **e** a evidência — sem inventar.

## Desenvolvimento

```bash
npm ci
npm run build
npm test
```

Trabalho acontece aqui no GitHub. Só leve para o PC quando o produto estiver lapidado.

## Licença

MIT. Este projeto é original; não contém código do REA nem do ArchiTools original.
