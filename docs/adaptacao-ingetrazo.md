# Adaptação v8.0.2 → IngeTrazo

## Por que o IngeTrazo

- Modelador 3D **livre e open source** (Python, GPL-3.0-or-later,
  [ingelibre/ingetrazo](https://github.com/ingelibre/ingetrazo)):
  Linux, Windows e macOS, BIM e IFC, abre arquivos `.skp`.
- Já tem **sistema de extensões** com catálogo público
  ([ingetrazo-extensions](https://github.com/ingelibre/ingetrazo-extensions)):
  ficha `.toml` + SHA-256, revisão automática sem executar o código.
- Já tem **assistente de IA** (`plugins/ai_assistant.py`, `core.ai`) e
  **ponte MCP** (`plugins/ai_bridge.py`, `docs/ai-bridge.md`).
- API de plugins documentada (`docs/plugins.md`, API 2) e instável
  em 0.x — fixar a versão testada do IngeTrazo.

## Mapa de tradução

| v8.0.2 (SketchUp / Ruby / CEF) | IngeTrazo (Python) |
|---|---|
| Loader `.rb` + `.rbz` | Pacote `maya_architools/` com `setup(app)` |
| Painel HTML/CEF (`ui/panel.html`) | Aba Qt na bandeja (`app.add_panel`) |
| Ferramenta Ruby (`.rbe`) | `Tool` (`tools.base`) + `on_activate` |
| Faces com material | Grupos com etiqueta BIM (`core.bim`, `IfcWall`) |
| Atributos de entidade | `group.ext["maya"]` (salvo no `.igz`) |
| Dados do documento | `app.document_data` (JSON-safe) |
| Undo manual | `SnapshotImport` / `ai.run_transactional` |
| Console Ruby | Console Python (`Ctrl+Shift+P`) |
| Render próprio / pano 360 | `render_blender.py` / Render Studio (já existem) |
| Terreno próprio | `scene.terrain.height_at(x, y)` (já existe) |
| IA por nuvem/chave | `ai/local_llama.py` — Ollama local, sem chave |

## Módulos da v8.0.2 e o destino

| Módulo | Destino no IngeTrazo |
|---|---|
| Ruas, calçadas e arborização | `modules/streets.py` — grupos paramétricos |
| Terreno CDT e pincel | `modules/terrain.py` — usa `scene.terrain` |
| Panorama 360° | Render Studio / Blender (já existe) — sem recriar |
| Fachadas e pele de vidro | `modules/facades.py` — grupo paramétrico, trava do ripado |
| Acessos (guardrails, rampas, portões) | `modules/access.py` — rampa com inclinação normatizada |
| Telhados (madeira, aço, esqueleto, telhas) | `modules/roofs.py` — parâmetros em `group.ext` |
| Água quente, registros, louças | `modules/hydro.py` — pontos em `document_data` |
| Catálogo Suvinil e edição | `modules/paint.py` — registro de materiais |
| Elétrica e iluminação | `modules/electrical.py` — pontos em `group.ext` |
| Paredes | `modules/walls.py` — **primeiro ciclo** (listar + somar) |

## O que NÃO foi trazido

- **Nada de licença/verificação**: o IngeTrazo é livre; não há o que
  desbloquear. Nenhum código do ArchiTools original foi copiado.
- **Nada de telemetria** nem endpoints remotos.
- **Nada de render próprio**: usa o Render Studio/Blender do IngeTrazo.

## Publicação no catálogo

1. Criar tag `v0.1.0` no nosso repositório.
2. Calcular o SHA-256 do pacote.
3. Enviar `extensions/maya_architools.toml` (ver `catalog/`) por PR
   para `ingelibre/ingetrazo-extensions`.
