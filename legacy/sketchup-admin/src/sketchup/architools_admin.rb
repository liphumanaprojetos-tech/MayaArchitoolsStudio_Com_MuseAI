# frozen_string_literal: true
# ArchiTools Admin AI — loader do plugin SketchUp (original, do zero).
# Registra o menu, abre o painel Admin (HTML/CEF) e expõe comandos
# que o servidor local chama via HTTP. Nenhuma rede externa.

module ArchiToolsAdmin
  module_function

  def wall_area_summary
    model = Sketchup.active_model
    return { ok: false, error: "nenhum modelo aberto" } unless model

    walls = []
    model.entities.grep(Sketchup::Face).each do |face|
      next unless face.material && face.material.name.to_s.match?(/parede|wall/i)

      walls << { id: face.entityID, area_m2: face.area }
    end
    { ok: true, evidence: walls, total_m2: walls.sum { |w| w[:area_m2] } }
  end
end
