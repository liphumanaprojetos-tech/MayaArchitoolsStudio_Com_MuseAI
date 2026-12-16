# Testes do primeiro ciclo — sem IngeTrazo, com objetos falsos.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extensions"))

from maya_architools.modules.walls import total_wall_area


def test_total_wall_area_sums_only_listed_walls():
    walls = [
        {"id": 1, "area_m2": 12.5},
        {"id": 2, "area_m2": 7.25},
        {"id": 3, "area_m2": None},  # sem área medida: conta zero, não quebra
    ]
    assert total_wall_area(walls) == 19.75


def test_total_wall_area_empty():
    assert total_wall_area([]) == 0.0
