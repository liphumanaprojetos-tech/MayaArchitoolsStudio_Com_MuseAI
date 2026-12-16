# Painel "Maya" — aba na bandeja lateral do IngeTrazo.
#
# Substitui o painel HTML/CEF do SketchUp (ui/panel.html). Aqui é Qt
# nativo, estreito e dobrável, como os painéis do próprio IngeTrazo.
# Mostra: status da IA local, módulos da v8.0.2 e o primeiro ciclo
# (listar paredes e somar áreas, com evidência).

from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from .modules.walls import list_walls, total_wall_area


class MayaPanel(QWidget):
    """Aba lateral Maya ArchiTools."""

    def __init__(self, app, parent=None):
        super().__init__(parent)
        self.app = app
        layout = QVBoxLayout(self)

        self.status = QLabel("IA local: não verificada (Ollama em localhost:11434)")
        layout.addWidget(self.status)

        self.result = QLabel("Nenhuma consulta ainda.")
        self.result.setWordWrap(True)
        layout.addWidget(self.result)

        walls_button = QPushButton("Listar paredes e somar áreas")
        walls_button.clicked.connect(self._on_walls)
        layout.addWidget(walls_button)

        layout.addStretch(1)

    def _on_walls(self):
        walls = list_walls(self.app.scene)
        total = total_wall_area(walls)
        self.result.setText(
            f"{len(walls)} paredes (etiqueta BIM IfcWall), "
            f"área total {total:.2f} m²."
        )
