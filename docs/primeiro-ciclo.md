# Primeiro ciclo — aprenda o truque

O padrão REA em miniatura, no seu ambiente:

1. **Pergunta:** "Liste as paredes e some as áreas."
2. **Ferramenta:** o agente chama `model.list_walls` (não adivinha).
3. **Evidência:** o SketchUp devolve a lista real, com id e área de cada parede.
4. **Resposta:** a IA soma e responde com o total **e** a lista como prova.
5. **Falha:** se o modelo estiver fechado, a ferramenta devolve erro e a IA explica — sem inventar número.

Quando esse ciclo fechar de ponta a ponta, o padrão está aprendido. Aí expandimos: ruas, telhados, fachadas, hidrossanitário — um módulo por vez, cada um com sua ferramenta e sua evidência.
