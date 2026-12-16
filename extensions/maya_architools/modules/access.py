# Acessos e segurança (v8.0.2: guardrails, ramps, sliding_gates).
#
# Adaptação: rampas seguem a norma de acessibilidade do projeto
# (Correio de Tramandaí) — inclinação e patamares são parâmetros do grupo.


def ramp_spec(slope_pct=8.33, width_m=1.2):
    """Especificação de uma rampa de acesso."""
    return {"module": "access", "kind": "ramp", "slope_pct": slope_pct, "width_m": width_m}
