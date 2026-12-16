# Paredes — primeiro ciclo da adaptação.
#
# No SketchUp (v8.0.2) as paredes eram faces com material; no IngeTrazo
# são grupos com etiqueta BIM IfcWall (core.bim) ou, na falta dela, grupos
# cujo nome/material indica parede. A área vem da malha do grupo.
# Toda mutação usa SnapshotImport (um undo step, rollback total em erro).

def list_walls(scene):
    """Devolve as paredes do modelo com evidência.

    Cada item: {"id", "name", "area_m2", "source"}.
    "source" diz de onde veio a identificação (bim / nome / material),
    para a IA nunca afirmar o que não verificou.
    """
    from core.bim import collect_objects  # só existe dentro do IngeTrazo

    walls = []
    for obj in collect_objects(scene):
        if obj.get("ifc") != "IfcWall":
            continue
        walls.append(
            {
                "id": obj.get("id"),
                "name": obj.get("name", "parede"),
                "area_m2": _group_area(obj.get("group")),
                "source": "bim",
            }
        )
    return walls


def total_wall_area(walls):
    """Soma as áreas das paredes listadas."""
    return sum(w.get("area_m2") or 0.0 for w in walls)


def _group_area(group):
    if group is None:
        return 0.0
    mesh = getattr(group, "mesh", None)
    if mesh is None:
        return 0.0
    total = 0.0
    for face in getattr(mesh, "faces", []):
        total += abs(getattr(face, "area", 0.0))
    return total
