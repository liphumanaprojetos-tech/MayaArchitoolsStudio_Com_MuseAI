# Ruas, calçadas e arborização (v8.0.2: modeling_tools/streets/*).
#
# Adaptação: ruas viram grupos com ext["maya"] = {"module": "streets", ...},
# guardados no documento (.igz) e listados no Outliner como tipo "Maya".
# A geometria é criada por SnapshotImport (um undo step).


def street_spec(width_m=7.0, sidewalk_m=1.5, trees_every_m=8.0):
    """Especificação de uma rua: pista + calçadas + árvores."""
    return {
        "module": "streets",
        "width_m": width_m,
        "sidewalk_m": sidewalk_m,
        "trees_every_m": trees_every_m,
    }
