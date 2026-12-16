# Água quente, registros e layout de louças (v8.0.2: hot_water, register_tool,
# fixture_layout, documentation/hydro_sheets).
#
# Adaptação: pontos hidráulicos são marcadores no modelo (posição + tipo),
# guardados em document_data da extensão; as pranchas saem do relatório
# do modelo, não de um gerador de PDF próprio.


def fixture_spec(kind="register", hot_water=False):
    """Especificação de um ponto hidráulico."""
    return {"module": "hydro", "kind": kind, "hot_water": hot_water}
