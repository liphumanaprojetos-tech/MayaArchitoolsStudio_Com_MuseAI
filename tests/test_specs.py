# Testes das especificações dos módulos — só conferem os contratos.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extensions"))

from maya_architools.modules import access, facades, hydro, paint, roofs, streets


def test_all_specs_carry_module_name():
    specs = [
        streets.street_spec(),
        roofs.roof_spec(),
        facades.facade_spec(),
        access.ramp_spec(),
        hydro.fixture_spec(),
        paint.paint_spec(),
    ]
    for spec in specs:
        assert spec["module"]


def test_facade_keeps_wood_slat_lock():
    # Trava de materiais do projeto: ripado vertical de madeira.
    assert facades.facade_spec()["slat"] == "wood_vertical"
