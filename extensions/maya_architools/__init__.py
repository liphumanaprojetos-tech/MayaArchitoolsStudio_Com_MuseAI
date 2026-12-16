# Maya ArchiTools para IngeTrazo — extensão original, do zero.
#
# Adaptação do ArchiTools v8.0.2 (SketchUp/Ruby/CEF) para o IngeTrazo
# (Python, open source, GPL-3.0-or-later). Nada aqui é código do ArchiTools
# original nem do IngeTrazo: é uma extensão nova que usa a API pública de
# plugins do IngeTrazo (docs/plugins.md, API 2) e a camada de IA local.
#
# Instalação: Extensions ▸ Open plugins folder → copie a pasta
# maya_architools/ para lá (ou instale pelo catálogo de extensões).
# Reinicie o IngeTrazo.
#
# O que ela faz: painel "Maya" na bandeja lateral + ferramentas de
# arquitetura (paredes, telhados, fachadas, ruas, terreno, hidrossanitário,
# elétrica, pintura) + IA Meta local e offline (Ollama/llama.cpp) que
# opera o modelo por ferramentas, com evidência — o padrão REA.

"""Maya ArchiTools — extensão de arquitetura para IngeTrazo."""

__version__ = "0.1.0"
__author__ = "By LiP Maya (@ByLipMaya)"
__license__ = "GPL-3.0-or-later"

try:
    # Só existe dentro do IngeTrazo; fora dele (testes) fica indisponível.
    from tools.base import Tool
except ImportError:  # pragma: no cover - fora do IngeTrazo
    Tool = object  # type: ignore

from .modules.walls import list_walls, total_wall_area


class MayaWallsTool(Tool):
    """Lista as paredes do modelo e soma as áreas."""

    name = "Maya: paredes"
    shortcut = None
    description = "Lista as paredes (grupos com etiqueta BIM IfcWall) e soma as áreas."

    def on_activate(self, viewport):
        walls = list_walls(viewport.scene)
        total = total_wall_area(walls)
        viewport.flash_status(
            f"{len(walls)} paredes, área total {total:.2f} m²", 5000
        )

    def on_deactivate(self, viewport):
        pass


def setup(app):
    """Registra painel, menu e ferramentas no IngeTrazo (API 2)."""
    from .panel import MayaPanel

    panel = MayaPanel(app)
    dock = app.add_panel("Maya", panel, icon="panel_levels")
    app.add_menu_action(
        "Maya ArchiTools…",
        lambda: app.show_panel(dock),
        "Ctrl+Shift+M",
        tip="Abre o painel Maya ArchiTools.",
    )
    app.add_outliner_kind(
        lambda group: (
            {"type": "Maya", "props": [("Módulo", group.ext.get("maya", {}).get("module", ""))]}
            if "maya" in (group.ext or {})
            else None
        )
    )
