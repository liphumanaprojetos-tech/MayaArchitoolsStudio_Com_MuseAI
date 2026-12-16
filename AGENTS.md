# Repository Guidelines — Maya ArchiTools para IngeTrazo

## Produto

Extensão de arquitetura para o IngeTrazo (modelador 3D livre, Python,
GPL-3.0-or-later): painel "Maya" + IA Meta local e offline (Ollama).
Adaptação original do ArchiTools v8.0.2 — não contém código do ArchiTools
original nem do IngeTrazo; usa só a API pública de plugins do IngeTrazo
(docs/plugins.md, API 2). Respostas em português brasileiro, claras, com
o próximo comando nomeado.

## Regras de ouro (herdadas do padrão REA)

- **Evidência antes de conclusão.** Distinguir observação, derivação,
  inferência e desconhecido. Sem evidência, declarar desconhecido.
- **Fail-closed.** Ferramenta sem acesso, modelo offline indisponível ou
  dado ambíguo: parar com mensagem clara e recuperação, não improvisar.
- **Local primeiro.** Nada de rede externa por padrão. O modelo Meta roda
  via Ollama/llama.cpp no PC (localhost:11434).
- **Mudanças aditivas e idempotentes**, com backup quando mexer em
  configuração.
- **Não persistir credenciais.** Nunca commitar chaves, tokens, senhas,
  licenças ou códigos de compra.

## Arquitetura (IngeTrazo)

- Extensão em `extensions/maya_architools/` (pacote Python, `setup(app)`).
- Ferramentas: subclasses de `tools.base.Tool`, um ciclo por vez.
- Mutações do modelo: `core.history.SnapshotImport` / `ai.run_transactional`
  (um undo step, rollback total em erro). Nunca tocar no documento fora
  da thread principal.
- Dados do documento: `app.document_data` / `group.ext["maya"]`
  (JSON-safe, salvo no .igz). BIM: `core.bim` (IfcWall etc.).
- IA local: `ai/local_llama.py` (stdlib, só localhost). O IngeTrazo já
  tem `core.ai` por chave de API — não usar; a nossa é offline.
- Trava de materiais: o ripado vertical de madeira cobre toda a face do
  volume de entrada; só a folha da porta dentro do ripado é móvel; o
  cinza é o elemento que desce atrás. Nunca trocar texturas.

## Desenvolvimento

- `python -m pytest tests/` (fixtures falsas, sem IngeTrazo)
- `python -m py_compile extensions/maya_architools/**/*.py`
- Testar no IngeTrazo só depois dos testes locais passarem.
- Não commitar `__pycache__/`, `dist/`, binários ou credenciais.
- A versão SketchUp/Ruby anterior vive em `legacy/sketchup-admin/`.
