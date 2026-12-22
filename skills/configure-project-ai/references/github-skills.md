# Escolha de skills complementares

## Identificar a lacuna

Usar instruções, documentação, manifestos, testes e amostras autorizadas. Relacionar tarefa, tecnologia, formato de entrada, resultado, recurso atual e prova esperada. Se necessário, perguntar só o que altera a seleção. Exemplo — “Você recebe uma tabela de quantitativos ou precisa ler uma planta?”

Conferir recursos nativos e skills no ambiente de destino. Registrar inventário desconhecido quando inacessível. Reutilizar o que atende, salvo pedido de comparação. Uma skill pode orientar o desenvolvimento. Conferir à parte o que o produto precisa executar em produção, como um importador, API ou serviço de busca.

## Escolher termos pelo problema

| Necessidade | Termos de busca possíveis | Prova |
| --- | --- | --- |
| Decisões perdidas entre sessões | project memory, decision log, ADR, handoff | Recuperar decisão alterada, motivo e fonte sem duplicar histórico. |
| Histórico, instruções ou logs extensos | context compression, progressive disclosure, token efficiency, tool output filtering | Medir a retomada incluindo síntese e consultas. Manter erros e restrições críticos. |
| Memória do produto | memory systems, retrieval, tenant isolation | Corrigir e excluir informação sem expor dados entre clientes. |
| Visual | frontend design, design system, accessibility, visual regression | Reutilizar componentes, verificar teclado, estados e telas. |
| Relatórios e contratos | docx template, pdf extraction, OCR, xlsx formulas | Comparar campos, unidades, fórmulas e estilo com a origem. |
| Engenharia | BIM, IFC, Revit schedule, DWG, quantity takeoff | Validar formato, unidade, revisão e identificador de origem. |
| Normas e tributos | jurisdição + tema, LGPD, ANPD, NF-e, IBS, CBS | Verificar ato, vigência, exceções e transição. |
| Sistemas e operação | tecnologia + RLS, migrations, API contract, testing, evals, rollback | Demonstrar negação, falha parcial e recuperação. |

Adaptar a outras áreas. Investigar todas as solicitadas, sinalizando as inaplicáveis. Pistas a revalidar conforme a tarefa — [histórico do projeto](https://github.com/SpillwaveSolutions/project-memory), [compactação](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/context-compression/SKILL.md), [memória persistente](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/memory-systems/SKILL.md), [interface e documentos](https://github.com/anthropics/skills), [recursos jurídicos](https://github.com/ThomasMoreAI/legal-skills-open). Procurar outras opções atuais. Não tratar essas pistas como aprovadas.

## Pesquisar e selecionar

1. Usar busca e leitura do GitHub, ou busca web restrita a github.com quando necessário. Usar só termos genéricos em português e inglês. Nunca expor clientes, contratos, código, caminhos privados, segredos ou dados pessoais. Acessar repositórios privados somente se indicados e autorizados.
2. Agrupar lacunas relacionadas, eliminar forks equivalentes e filtrar por descrição. Consultar o arquivo original de cada finalista. Exemplos — `path:SKILL.md "project memory"` na busca de código ou `site:github.com "SKILL.md" "context compression"` na web. Sem acesso, fornecer consultas adaptadas. Distinguir busca indisponível, pesquisa sem resultado e fonte não verificada.
3. Conferir autor, nome, gatilho, tipo real de recurso, versão, sistema, custos, serviços, dependências, manutenção e licença da pasta e do projeto. Se os termos faltarem ou divergirem, deixar a adoção pendente. Referenciar o SKILL.md com link direto, data e revisão verificada quando disponível. Distinguir ramo móvel, commit e hash de arquivo.
4. Inspecionar como texto instruções, scripts e hooks relevantes para gravação, rede, instalação ou acesso a dados. Informar limites da inspeção. Rejeitar privilégios desnecessários, envio oculto ou registro de credenciais em notas. Referir apenas o nome lógico das variáveis. Não copiar, executar, instalar ou habilitar pela busca.
5. Comparar as finalistas com os recursos atuais e um procedimento local simples. Para memória, conferir quanto texto entra sempre, qual trecho volta por consulta, como atualizar e invalidar e se o custo total por entrega aceita melhora. Usar o [guia de eficiência](efficiency.md) para medir. Evitar carregar todas as skills em cada tarefa. Encerrar quando houver evidência suficiente para a escolha, respeitando a abrangência pedida.
6. No pilar 4, apontar a melhor opção, motivo, principal limite, permissões, teste isolado com dados fictícios e reversão. Separar recomendação de evidência, instalação e ativação. Se faltar solução adequada, propor procedimento ou skill local. Atualizar apenas as áreas afetadas por mudanças ou nova verificação solicitada.

## Leis e normas

Para afirmação jurídica, consultar a publicação primária aplicável. Registrar órgão, ato, dispositivo, URL, consulta, data do fato, vigência, jurisdição, exceções, requisito, teste e revisor. No Brasil, considerar Planalto, diário oficial, ANPD, Receita Federal, portal da NF-e, SEFAZ ou município conforme o caso. Para normas, verificar editor, edição e acesso autorizado.

Distinguir obrigação, orientação e política interna. Sem fonte válida ou em conflito, registrar a pendência e impedir a automação da hipótese. Encaminhar decisões de impacto jurídico ou fiscal relevante para validação profissional.
