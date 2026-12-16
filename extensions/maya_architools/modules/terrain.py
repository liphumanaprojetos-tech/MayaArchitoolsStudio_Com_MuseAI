# Terreno CDT e pincel (v8.0.2: modeling_tools/terrain/*).
#
# Adaptação: o IngeTrazo já tem terreno 3D (scene.terrain, height_at).
# Este módulo usa essa base: lê a altura do terreno e apoia a implantação
# (ruas, fundações) sobre ele, em vez de recriar um terreno próprio.


def ground_height(scene, x, y):
    """Altura do terreno no ponto (x, y), em metros, ou None fora da área."""
    terrain = getattr(scene, "terrain", None)
    if terrain is None:
        return None
    return terrain.height_at(x, y)
