# Catálogo de cores e edição de materiais (v8.0.2: Suvinil, wall_paint,
# element_edit, custom_texture).
#
# Adaptação: cores vivem no registro de materiais do IngeTrazo
# (scene.materials; por face, attrs["mat"]). A extensão só aplica cores
# do catálogo por nome — nunca inventa um código de cor.


def paint_spec(catalog="suvinil", color_name=""):
    """Especificação de uma pintura: catálogo + nome da cor."""
    return {"module": "paint", "catalog": catalog, "color_name": color_name}
