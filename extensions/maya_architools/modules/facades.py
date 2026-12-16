# Fachadas e pele de vidro (v8.0.2: curtain_wall, facade_elements, facade_kit).
#
# Adaptação: a fachada é um grupo paramétrico (módulo, vidro, ripado).
# Trava de materiais do projeto (memória do usuário): o ripado vertical de
# madeira cobre toda a face do volume de entrada; só a folha da porta
# dentro do ripado é móvel; o cinza é o elemento que desce atrás.
# A extensão nunca troca texturas ao gerar ou editar a fachada.


def facade_spec(system="curtain_wall", glass="clear", slat="wood_vertical"):
    """Especificação de uma fachada: sistema, vidro e ripado."""
    return {
        "module": "facades",
        "system": system,
        "glass": glass,
        "slat": slat,  # wood_vertical cobre toda a face do volume de entrada
    }
