# MayaArchitoolsStudio_Com_MuseAI

Painel Admin + IA Meta local e offline para o fluxo de arquitetura no SketchUp — a IA chama ferramentas, lê a evidência e só então responde ou executa.

## Agora: Maya ArchiTools para IngeTrazo

O projeto virou uma **extensão original para o [IngeTrazo](https://github.com/ingelibre/ingetrazo)** — modelador 3D livre e open source (Python, GPL-3.0-or-later), que abre arquivos `.skp` e já tem BIM/IFC, sistema de extensões com catálogo público e assistente de IA nativo.

É a adaptação da versão **ArchiTools v8.0.2** para esse ambiente, feita do zero em Python, usando só a API pública de plugins do IngeTrazo (API 2). Nada de código do ArchiTools original, nada de licença para desbloquear — o IngeTrazo já é livre.

## O que tem aqui

```
extensions/maya_architools/
├── __init__.py          setup(app): painel "Maya" + ferramenta de paredes
├── panel.py             aba Qt na bandeja lateral
├── ai/local_llama.py    modelo Meta local (Ollama, localhost, sem chave)
└── modules/             os módulos da v8.0.2, adaptados
    ├── walls.py         primeiro ciclo: listar paredes + somar áreas
    ├── streets.py       ruas, calçadas e arborização
    ├── terrain.py       terreno (usa scene.terrain do IngeTrazo)
    ├── roofs.py         telhados (madeira, aço, esqueleto, telhas)
    ├── facades.py       fachadas e pele de vidro (trava do ripado)
    ├── access.py        rampas, guardrails, portões
    ├── hydro.py         água quente, registros, louças
    ├── paint.py         catálogo de cores e materiais
    └── electrical.py    elétrica e iluminação
docs/adaptacao-ingetrazo.md   mapa completo Ruby → Python
catalog/maya_architools.toml  ficha para o catálogo de extensões
tests/                        testes (pytest, sem IngeTrazo)
legacy/sketchup-admin/        a versão anterior (SketchUp/Ruby/TS)
```

## Instalar

Extensions ▸ Open plugins folder → copie a pasta `extensions/maya_architools/` para lá → reinicie o IngeTrazo.

## Desenvolver

```bash
python -m pytest tests/
python -m py_compile extensions/maya_architools/**/*.py
```

## Licença

GPL-3.0-or-later (mesma do IngeTrazo).
