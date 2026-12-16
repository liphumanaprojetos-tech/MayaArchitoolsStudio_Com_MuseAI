# Telhados (v8.0.2: roof_skeleton, roof_steel, roof_structure, roof_tiles).
#
# Adaptação: o esqueleto (madeira/aço) e as telhas são parâmetros do grupo
# (group.ext["maya"]), não geometria solta — editar o grupo reconstrói o
# telhado no lugar, como o Windowizer faz com janelas.


def roof_spec(kind="tiles", pitch_deg=30.0, structure="wood"):
    """Especificação de um telhado: tipo, inclinação e estrutura."""
    return {
        "module": "roofs",
        "kind": kind,  # tiles | skeleton | steel
        "pitch_deg": pitch_deg,
        "structure": structure,  # wood | steel
    }
