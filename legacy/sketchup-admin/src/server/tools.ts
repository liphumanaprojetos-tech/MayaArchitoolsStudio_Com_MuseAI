// Catálogo de ferramentas do servidor local.
// Cada ferramenta: nome, descrição, entrada, saída com evidência.
// O servidor nunca inventa dados do modelo: ele executa e devolve o que voltou.

export interface ToolResult<T = unknown> {
  ok: boolean;
  evidence: T;
  source: string;
  limitations: string[];
}

export interface Tool {
  name: string;
  description: string;
  run: (input: Record<string, unknown>) => Promise<ToolResult>;
}

// Implementação real: delega ao bridge do SketchUp (HTTP local).
// Aqui fica o contrato; o adaptador vive em src/bridge/.
export const toolCatalog: string[] = [
  "model.list_walls", // lista paredes: id, material, área
  "model.total_wall_area", // soma áreas das paredes
  "model.list_entities", // lista entidades por tipo
  "model.summary", // contagem de entidades, materiais, camadas
  "admin.status", // status do servidor, modelo e IA local
];
