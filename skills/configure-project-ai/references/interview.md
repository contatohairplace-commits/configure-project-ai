# Roteiro de diagnóstico em dez pilares

## Como escolher a próxima pergunta

Começar pelo fluxo que alguém precisa concluir. Identificar qual resposta mudaria mais o escopo ou evitaria o erro mais caro. Fazer essa pergunta primeiro. Depois, eliminar perguntas já respondidas. Usar os itens abaixo como alternativas conforme o caso.

**Abertura possível** — “Qual é a primeira tarefa que uma pessoa precisa conseguir terminar no sistema?” Se o usuário já a descreveu, avançar para a principal incerteza, por exemplo “Quando o mesmo pedido chega duas vezes, o que deve acontecer na segunda vez?”

**Rodada típica** — “Entendi que a equipe registra serviços em locais com sinal instável. Recomendo salvar o rascunho no aparelho e indicar claramente o que ainda não foi enviado. Isso exige tratar reenvios. A equipe precisa concluir o serviço sem conexão ou basta começar o registro?”

**Quando a resposta for ‘não sei’** — Apresentar uma recomendação reversível e a consequência. Marcar como proposta. Se a decisão envolver quem pode autorizar uma ação, uso de dados sensíveis ou efeito externo, deixar o ponto em aberto até haver base suficiente. Avançar nos itens independentes.

**Quando houver decisões delegadas** — Avançar com propostas fundamentadas. Na entrevista, confirmar o entendimento em uma frase, informar o tema e perguntar uma decisão por vez. Agrupar até quatro perguntas relacionadas se preferirem rapidez. Distinguir o resultado desejado da viabilidade técnica e explicar a alternativa em linguagem de negócio.

**Quando o solicitante já tiver um projeto** — Comparar o pedido com instruções locais, fontes atuais e evidências de execução. Distinguir intenção documentada, comportamento observado e recomendação. Se o usuário pedir um questionário completo, apresentar o banco adaptado ao escopo.

## 1. Especificação e critérios de aceite

- Quem faz o quê hoje? Qual etapa falha? Que resultado define sucesso? Qual o primeiro fluxo completo, do gatilho à confirmação? Quais exceções são mais caras?
- Delimitar primeira versão, exclusões, prazo, orçamento, equipe e restrições. Definir requisitos funcionais FR e de qualidade NFR com IDs estáveis. Perguntar por acessibilidade, dispositivos, volume, disponibilidade, modo offline e recuperação quando afetarem o uso.
- Escrever critérios observáveis no formato “Dado… quando… então…”. Incluir uma falha ou permissão negada em fluxos sensíveis. Não atribuir números arbitrários a metas. Se faltarem medidas, definir como obtê-las.

## 2. Arquitetura, contexto e continuidade

- Há solução existente, linguagem ou hospedagem obrigatória? Quais sistemas possuem os dados oficiais? Identificar limites entre módulos, interfaces, entidades, identidades, estados e dependências externas. Se há migração, registrar compatibilidade, reconciliação e reversão.
- Para mudanças relevantes, comparar manter o desenho atual com a alternativa mais simples que atende ao requisito. Explicar custo de operação e sinal para rever a escolha. Se a interface é central, mapear jornada, componentes existentes e estados de carregamento, vazio, erro e sucesso.
- Listar por tarefa as fontes mínimas, ordem de consulta, atualização, acesso e responsável. Tornar AGENTS.md um mapa curto. Registrar contexto de retomada no documento existente quando autorizado. Se não houver gravação, fornecer um resumo portátil.
- Identificar o que se repete a cada sessão. Preferir leitura por título ou ID e um registro curto de retomada. Se houver perda recorrente ou excesso de contexto, aplicar o [guia de eficiência](efficiency.md) e pesquisar alternativas no pilar 4.

## 3. Prompts e delegação de tarefas

- Quais tarefas serão recorrentes? O que o agente receberá e qual formato o próximo consumidor exige? Separar instrução, referências e conteúdo não confiável. Para dados estruturados, definir esquema e comportamento com campos ausentes ou inválidos.
- Produzir um pedido reutilizável ligado aos IDs do projeto. Incluir objetivo, fontes, escopo permitido, proibições, saída, evidência, parada e escalonamento. Para IA no produto, versionar instruções relevantes e testar mudanças contra os mesmos casos.

## 4. Skills e procedimentos

- Usar o fluxo dos pilares 1 e 2 para entender o que precisa ser automatizado, quais formatos entram e saem, onde os dados podem circular e quais recursos já existem. Se houver dúvida material, perguntar com um exemplo. Para memória, esclarecer se a equipe quer retomar decisões de desenvolvimento ou se cada usuário do produto terá seu próprio histórico. Para visual, distinguir criar uma interface de revisar uma tela existente.
- Pesquisar as lacunas no GitHub pelo roteiro de descoberta indicado em SKILL.md. Consultar as fontes, comparar alternativas e confrontar cada opção com uma tarefa real. Dispensar a busca se o usuário a proibiu. Se a tarefa já for atendida e não houver pedido de comparação, justificar a reutilização.
- Recomendar um conjunto mínimo. Para cada escolha, indicar gatilho, quando evitar, entradas, procedimento, recursos permitidos, saída verificável, responsável e primeiro teste. Registrar o que segue incerto. Separar a análise documental da instalação e da execução.
- Revisitar a escolha quando os pilares seguintes revelarem uma dependência, formato ou risco relevante. Em temas legais e fiscais, confirmar se a jurisdição e o período estão definidos antes de atribuir uma obrigação.

## 5. Ferramentas, integrações e MCP

- Qual informação ou ação cada integração oferece? Existe interface direta suficiente? Recomendar o protocolo MCP quando a reutilização padronizada justificar seu custo. Registrar ferramenta e ações por ambiente, escopo, autorização, validação, retorno, falha e alternativa.
- Em escritas externas, perguntar o que ocorre se o serviço executar e a confirmação se perder. Definir identificação da operação, prevenção de duplicidade, consulta ao estado antes de repetir, limites de tentativa e revisão humana de resultado incerto. Referir credenciais apenas por nome lógico.

## 6. Agentes, orquestração e handoffs

- Qual parte exige outra permissão, revisão independente ou trabalho em paralelo? Começar com um executor e papéis explícitos. Acrescentar especialistas só se resolverem um problema observado. Etapas fixas podem usar código comum.
- Para cada papel, registrar missão, escopo de arquivos/dados, entrada mínima, ferramentas, ações permitidas e proibidas, entrega e saída de erro. Indicar quem integra alterações, quem aprova e quem mantém o controle. Se dois executores puderem editar o mesmo artefato, definir ordem ou isolamento.
- Em consulta, o coordenador retém a decisão. Em handoff, registrar quem assume, tarefa, estado, evidências, pendências, limite de tentativas, parada e eventual retorno. Prever o caso em que o destinatário recusa ou está indisponível.

## 7. Recuperação de conhecimento e RAG

- O dado é um saldo, um código exato ou uma cláusula em documentos? Consultar a fonte transacional para valores atuais. Preferir busca exata para identificadores. Considerar recuperação com geração (RAG) quando uma resposta exigir conteúdo externo selecionado. Escolher busca textual, semântica ou híbrida de acordo com os casos reais.
- Quando aplicável, registrar origem, versão, autorização antes e durante a busca, atualização e exclusão, recortes, indexação, seleção, citações e comportamento sem fonte ou com versões conflitantes. Avaliar separadamente recuperação, fidelidade da resposta e isolamento de dados. Dispensar essa infraestrutura se a leitura direta for suficiente.

## 8. Ambiente de execução e verificações

- Identificar ambiente local, testes, homologação e produção conforme existam. Consultar manifesto, gerenciador de dependências, comandos e fluxos de integração contínua. Diferenciar comando encontrado, executado e aprovado por resultado. Não executar scripts só para preencher a documentação.
- Para cada controle, anotar regra, local de aplicação, verificação, evidência e ação em caso de falha. Incluir isolamento de alterações, retomada, restauração de dados e reversão quando cabíveis. Definir o que permite iniciar e o que comprova conclusão de uma tarefa.

## 9. Testes de software e avaliações da IA

- Ligar requisito → tarefa → caso → evidência. Separar teste de software, avaliação do agente de desenvolvimento e avaliação da IA embarcada. Para cada teste, registrar cenário, resultado observável, método, responsável e evidência ou “não executado”.
- Em fluxos críticos, incluir sucesso, negação ou falha e recuperação. Para IA probabilística, definir conjunto representativo independente, comparação com uma referência, repetições compatíveis com o risco, qualidade, latência e custo por tarefa bem-sucedida. Separar casos de ajuste dos casos de avaliação. Tratar vazamento de dados e ações indevidas como falhas próprias, sem escondê-las em médias.
- Para IA embarcada, esclarecer qual decisão o modelo auxilia, quando deve se abster, como encaminhar à pessoa responsável e como o produto opera em caso de indisponibilidade. Identificar versão de modelo, prompt, ferramentas e dados usados na avaliação, quando disponíveis.
- Comparar tokens por tarefa aceita nos mesmos casos quando houver medição. Incluir repetições, ferramentas, memória e agentes sem dupla contagem. Rejeitar perdas de qualidade. Sem telemetria, separar volume de texto de consumo real.

## 10. Segurança, governança e operação

- Mapear pessoa ou serviço × ação × dados × ambiente. Para várias empresas, verificar o vínculo com a empresa autorizada no serviço e no acesso a dados, incluindo busca, cache, anexos, exportações e filas quando existirem. Especificar teste negativo entre empresas e perfis.
- Identificar dados sensíveis, restrições de uso, destino, retenção, descarte e proteção de registros. Evitar reproduzir dados pessoais em exemplos. Registrar exigências legais a validar, sem deduzi-las do setor.
- Em ações com efeito real, definir autoridade, revisão proporcional ao risco e como reconciliar falhas. Planejar alertas, limite de gasto, responsável por incidentes, interrupção e retorno à versão anterior. Usar apenas os controles pertinentes ao projeto.

## Encerrar ou retomar

Para cada pilar, registrar a decisão que influencia o trabalho ou o motivo para dispensá-lo. Na retomada, perguntar apenas por mudanças que afetem a próxima tarefa. Se faltar uma informação, descrever exatamente qual etapa depende dela. Encerrar com o menor fluxo completo que possa demonstrar valor e uma forma de detectar falhas.
