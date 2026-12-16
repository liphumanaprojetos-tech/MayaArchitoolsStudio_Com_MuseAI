# Elétrica e iluminação (origem do ArchiTools: aceromigon_electrical_tools).
#
# Adaptação: pontos elétricos e luminárias são grupos com ext["maya"];
# a iluminação de cena usa as luzes do IngeTrazo, não um render próprio.


def point_spec(kind="outlet", circuit=""):
    """Especificação de um ponto elétrico."""
    return {"module": "electrical", "kind": kind, "circuit": circuit}
