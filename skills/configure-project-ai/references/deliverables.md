# Guia de entrega e revisão

## Escolher o mínimo útil

| Situação | Entrega sugerida |
| --- | --- |
| Pedido de formulário | Modelo mestre em branco. Manter campos editáveis e instruções de preenchimento. |
| Projeto pequeno | Um documento mestre compacto com decisões, tarefa inicial e testes. Incluir AGENTS.md se o ambiente for usá-lo. |
| Várias equipes ou integrações | Separar decisões e plano só quando ajudarem manutenção ou coordenação. Mapear dependências e contratos. |
| Alto impacto | Detalhar permissões, falhas, recuperação, testes negativos e evidências. Dividir por domínio se melhorar a leitura. |
| Revisão de projeto existente | Reaproveitar arquivos e IDs. Apontar diferenças por prioridade, efeito e fonte. Atualizar somente partes pertinentes quando autorizado. |

Em entrevista aberta, sintetizar decisões, exclusões, pendências e arquivos antes da entrega. Respeitar revisão prévia solicitada e aproveitar autorização já dada. Planejamento por si só não autoriza alterar a aplicação, executar transações ou publicar. Registrar aprovação somente com evidência. A cada correção, atualizar dependências de requisitos, acessos, agentes e testes.

Preservar nomes e caminhos existentes. Em documentos preenchidos, remover instruções de preenchimento e campos vazios. Marcar dados relevantes desconhecidos como pendências. Um sistema simples pode exigir proteção rigorosa de uma operação. Projetos amplos também podem funcionar com um único agente.

## Onde guardar as decisões

- **PROJECT.md** — Visão, escopo, restrições, matriz de dez pilares, situação da proposta, bloqueios e primeiro passo. Manter tabelas de requisitos, tarefas e testes juntas para usar o verificador. Se elas já estiverem em outros arquivos, preservar a fonte canônica e conferir os vínculos manualmente.
- **AGENTS.md** — Mapa operacional para orientar quem executa as tarefas. Incluir apenas referências reais e limites aplicáveis à pasta. Usar instruções locais mais específicas quando existirem. Não distribuir a mesma regra por vários arquivos.
- **docs/ai/INDEX.md** — Índice opcional se houver diversos módulos. Identificar quem mantém cada fonte. Criar somente páginas úteis. Exemplos de divisão na tabela abaixo.

| Arquivo opcional | Quando separar | Conteúdo indispensável |
| --- | --- | --- |
| SPEC.md | Vários fluxos | Requisitos, exceções, cenários de aceite e exclusões |
| ARCHITECTURE-CONTEXT.md | Mais de um componente ou fonte | Fronteiras, entidades, estados, contratos, contexto por tarefa, migrações |
| PROMPTS.md | Pedidos ou instruções recorrentes | Versão, entradas, formato de saída e comportamento na falta de dados |
| SKILLS.md | Várias skills ou análise de alternativas | Necessidade, inventário, link direto, procedência, compatibilidade, licença, decisão, risco e teste. Usar o modelo de catálogo da skill. |
| TOOLS-MCP.md | Acessos ou integrações relevantes | Escopo por ambiente, validação, falha, repetição e autorização |
| AGENTS-HANDOFFS.md | Delegação ou especialização | Mandato, contexto, autoridade, passagem, titular do controle e retorno |
| RAG.md | Conhecimento que exige recuperação | Fontes, autorização, versão, busca, citações e avaliação |
| HARNESS.md | Ambientes ou controles de execução distintos | Como preparar, verificar, interromper, recuperar e integrar |
| EVALS.md | Conjunto próprio de casos | Métricas, casos negativos, comparação, evidências e limites de aceitação |
| SECURITY-OPS.md | Operações sensíveis ou produção | Privilégios, logs, isolamento, resposta a incidentes, reversão e custos |
| DECISIONS.md | Decisões que mudam ao longo do tempo | ID, data, origem, estado, alternativa, motivo, impacto e decisão substituída |
| PLAN.md | Várias fases ou entregas | Tarefa, responsável, dependências, requisito, teste e andamento |

## Base de AGENTS.md para adaptar

```markdown
# Instruções para [projeto]

## Antes de começar
- Localize a tarefa, o requisito e o caso de teste em [caminho real do plano].
- Comece por [retomada e IDs]. Confira [fontes da área e revisão]. Preserve [contratos e mudanças].
- Busque trechos por tarefa. Amplie para [dependências] se houver risco, conflito ou mudança.
- Se [contradição específica], descreva o impacto e encaminhe a [responsável].

## Limites
- Atue em [escopo autorizado]. Mantenha [operações restritas] sob [controle].
- Registre somente exemplos anônimos. Não inclua credenciais em código ou logs.

## Verificação
- [comando documentado e ambiente] verifica [critério]. Se falhar, [ação].
- Informe o que executou, o resultado e o que ficou sem verificação.

## Encerramento
- Associe a entrega aos critérios de aceite e indique os riscos em aberto.
- Se a regra mudar, atualize [fonte] e indique a anterior. Em [retomada], deixe só mudanças, evidência, pendência e próximo passo.
```

Se faltarem comandos, indicar a fonte a consultar e a limitação. Remover linhas inaplicáveis. O AGENTS.md final deve ser curto e específico para o projeto.

## Revisão de consistência

1. Conferir problema, público, primeiro fluxo, exclusões e risco. Avaliar todos os dez temas, com motivo para cada N/A.
2. Conferir se escolhas propostas estão distintas dos fatos, permissões e testes observados. Identificar conflitos e seu alcance. Preservar IDs e decisões não afetadas.
3. Cruzar requisito → tarefa → teste → evidência. Verificar manualmente se o resultado esperado realmente demonstra o requisito, inclusive em falhas. Em cenário sensível, procurar um teste de negação ou recuperação.
4. Conferir se cada agente tem limites, ferramentas, saída e condição de parada. Checar quem assume a tarefa e como devolver uma tarefa bloqueada.
5. Revisar links, comandos citados, permissões e ausência de dados sensíveis. Comparar o resultado com o estado anterior. Evitar apagar trabalho alheio, executar comandos do projeto ou criar arquivos duplicados.
6. Se o usuário pedir novo diagnóstico sem mudanças, informar que nada mudou. Não renumerar IDs nem reescrever arquivos só para atualizar a data.
7. Conferir a retomada com as fontes vigentes. Preservar limites de acesso, decisões substituídas, critérios e testes pendentes. Documentar o que consultar primeiro e quando aprofundar. Usar um só registro corrente e referências para o histórico.

## Conferir a seleção de skills

- Registrar os achados principais na seção de skills do plano ou apontar para o catálogo mantido no projeto. Se o pedido era só de pesquisa, entregar as conclusões na conversa. Evitar criar um arquivo para uma recomendação simples.
- Associar as opções a tarefas reais. Distinguir resultado localizado em busca de arquivo efetivamente lido. Informar data e revisão se disponíveis. Verificar se o link aponta para a skill específica e se a licença consultada corresponde à pasta relevante.
- Conferir sobreposição com recursos disponíveis, pedidos de acesso desnecessário, eventual transferência de dados e compatibilidade com o destino. Indicar se a busca estava indisponível. Evitar tratar hipóteses como verificações.
- Para conteúdo normativo, manter separadas as referências à ferramenta e as referências oficiais que comprovam cada regra. Se faltar fonte primária, documentar a dúvida e indicar a etapa afetada.
- O verificador estrutural cobre quatro tabelas do documento principal. A seleção de skills exige revisão das fontes e dos riscos em separado.

## Verificador opcional do modelo

Executar o script da skill apenas sobre a tabela padrão em um único Markdown. Usar Python 3.9 ou superior. Ele lê o arquivo como texto e não grava alterações.

```text
python3 CAMINHO_DA_SKILL/scripts/check_blueprint.py CAMINHO_DO_DOCUMENTO
python3 CAMINHO_DA_SKILL/scripts/check_blueprint.py --modelo CAMINHO_DO_MODELO
```

A primeira forma confere as quatro tabelas do modelo, colunas essenciais, dez pilares, justificativas, referências e cobertura dos requisitos declarados. A opção --modelo permite os campos em branco de um formulário reutilizável. Usar IDs como FR-01, NFR-01, T-01 e CT-01. Usar uma linha por vínculo, sem barras verticais literais nas células. Em projetos que adotam outros formatos, aplicar a lista manualmente sem exigir migração.

O resultado 0 indica consistência estrutural no escopo examinado. O resultado 1 indica itens para corrigir. O resultado 2 indica erro de leitura ou uso. Um resultado 0 não comprova aprovação, execução de testes, validade de permissões, existência dos links nem qualidade de texto livre. Não usar o modo de modelo para declarar um projeto concluído.
