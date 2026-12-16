# Repository Guidelines — ArchiTools Admin AI

## Produto

Ferramenta local para SketchUp: painel Admin + IA Meta offline. A IA é a usuária principal das ferramentas; por trás dela há uma pessoa que pode não conhecer o termo técnico. Respostas em português brasileiro, claras, com o próximo comando nomeado.

## Regras de ouro (herdadas do padrão REA)

- **Evidência antes de conclusão.** Distinguir observação, derivação, inferência e desconhecido. Sem evidência, declarar desconhecido — nunca inventar.
- **Fail-closed.** Ferramenta sem acesso, modelo offline indisponível ou dado ambíguo: parar com mensagem clara e recuperação, não improvisar.
- **Local primeiro.** Nada de rede externa por padrão. O modelo Meta roda via Ollama/llama.cpp no PC.
- **Mudanças aditivas e idempotentes**, com backup quando mexer em configuração.
- **Não persistir credenciais.** Nunca commitar chaves, tokens, senhas ou licenças.

## Arquitetura

Dependências fluem para dentro: contratos de ferramentas → adaptadores (Ollama, SketchUp) → servidor → UI/skill. Código de provider fora da camada de domínio.

## Desenvolvimento

- `npm ci`, `npm run build`, `npm test`, `npm run check`
- Testar ferramentas com dados falsos (fixtures) antes de testar no SketchUp.
- Não commitar `dist/`, `node_modules/`, binários ou credenciais.
