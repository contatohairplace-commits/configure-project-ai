# Plano de desenvolvimento com IA • [nome do projeto]

**Versão** [ ] · **Data** [ ] · **Responsável** [ ] · **Situação** Rascunho

Comece pelas cinco respostas abaixo. Preencha os detalhes que mudam uma decisão. Em um projeto pequeno, resuma os temas opcionais na matriz e remova as seções sem uso. Mantenha os identificadores dos requisitos, tarefas e testes ao revisar o plano.

## Comece por aqui

1. Quem vai usar o sistema e qual problema precisa resolver? [ ]
2. Qual é a primeira tarefa que essa pessoa precisa concluir, do começo ao fim? [ ]
3. Onde o erro mais grave poderia acontecer e qual seria a consequência? [ ]
4. A IA ajudará a equipe a desenvolver, fará parte do produto ou terá os dois usos? [ ]
5. O que já existe e quais restrições de tecnologia, prazo, custo ou acesso precisam ser respeitadas? [ ]

**Resultado esperado e como medir** [ ]

**Primeira versão** [ ]

**Fora do escopo** [ ]

**Complexidade e motivo** [ ]

**Risco principal e quem decide** [ ]

## Matriz dos dez pilares

Use **Confirmado** para uma escolha aceita ou um fato sustentado pela fonte, **Proposto** para uma recomendação, **Pendente** para uma questão em aberto e **N/A** com o motivo para um item dispensado. Registre a prova de execução separadamente. Uma escolha aceita ainda pode estar sem implementação.

Se for usar a conferência automática da skill, mantenha os cabeçalhos, os nomes dos dez pilares e as quatro tabelas de matriz, requisitos, testes e plano de entrega. Remova as linhas de exemplo que não se aplicarem e ajuste os vínculos.

| Pilar | Decisão ou pergunta aberta | Motivo e custo ou limite | Estado | Fonte ou responsável |
| --- | --- | --- | --- | --- |
| 01 Especificação | [ ] | [ ] | Pendente | [ ] |
| 02 Arquitetura e contexto | [ ] | [ ] | Pendente | [ ] |
| 03 Prompts | [ ] | [ ] | Pendente | [ ] |
| 04 Skills | [ ] | [ ] | Pendente | [ ] |
| 05 Ferramentas e MCP | [ ] | [ ] | Pendente | [ ] |
| 06 Agentes e handoffs | [ ] | [ ] | Pendente | [ ] |
| 07 Recuperação e RAG | [ ] | [ ] | Pendente | [ ] |
| 08 Ambiente de execução | [ ] | [ ] | Pendente | [ ] |
| 09 Testes e avaliações | [ ] | [ ] | Pendente | [ ] |
| 10 Segurança e operação | [ ] | [ ] | Pendente | [ ] |

## 1. Requisitos e aceite

Descreva o comportamento esperado e a falha que deve ser evitada. Use FR para uma funcionalidade e NFR para uma condição de qualidade, como tempo de resposta ou acessibilidade.

| Requisito | Comportamento | Prioridade | Critério observável |
| --- | --- | --- | --- |
| FR-01 | [ ] | [ ] | Dado [ ], quando [ ], então [ ] |
| NFR-01 | [ ] | [ ] | [Como medir e qual resultado aceitar] |

**Regras, exceções e transições de estado** [ ]

> Exemplo fictício de preenchimento. FR-01 exige que o reenvio de uma manutenção já salva preserve um único registro. T-01 trata a confirmação após queda de conexão. CT-01 simula a perda da resposta e o reenvio. A prova esperada é um único serviço no histórico com o mesmo identificador. Antes de rodar o caso, registre “Não executado”. Depois, informe o resultado observado, mesmo quando o teste falhar.

## 2. Arquitetura e contexto

- **Fluxo de dados** [origem → módulo → armazenamento → destino]
- **Tecnologias e limites entre módulos** [o que existe, o que se propõe e por quê]
- **Entidades e regras de integridade** [quem pode alterar, identificadores e duplicidades]
- **Interface e ambiente de uso** [dispositivos, conectividade, acessibilidade e estados de erro]
- **Fontes oficiais por tarefa** [caminho, ordem de leitura, acesso, versão e responsável]
- **Mudanças em sistema existente** [compatibilidade, migração, reconciliação e reversão]

### Memória e uso de tokens

- **Para começar** [tarefa, instruções obrigatórias, registro de retomada e seções ou IDs a consultar]
- **Para aprofundar** [quando abrir a fonte completa, quais regras ou evidências não podem ser resumidas]
- **Para continuar** [onde guardar decisões, o que atualizar, como invalidar e isolar por projeto ou cliente]

## 3. Pedido reutilizável para o agente

> Execute [tarefa] vinculada a [requisito]. Comece por [fontes e IDs]. Amplie se [risco ou mudança]. Altere somente [escopo]. Preserve [restrições]. Entregue [saída] e comprove [critério] com [teste]. Se [condição de parada], registre [evidência] e encaminhe para [responsável].

**Para IA no produto** [entradas e saídas válidas, versão das instruções e tratamento de informação ausente]

## 4. Procedimentos e skills

| Procedimento | Quando usar ou evitar | Entradas, recursos e saída | Como verificar | Disponibilidade e responsável |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [ ] |

### Skills complementares encontradas no GitHub

**Ambiente de destino e recursos existentes** [o que já atende e onde falta cobertura]

**Data, escopo e limites da busca** [consultas genéricas, arquivos lidos ou impedimento de acesso]

| Requisito ou tarefa | Necessidade | Candidata e link direto | Motivo e riscos | Decisão e teste proposto |
| --- | --- | --- | --- | --- |
| [ID] | [ ] | [nome e URL do SKILL.md] | [ ] | [ ] |

**Compatibilidade e procedência** [ambiente, dependências, licença, manutenção, permissões e versão inspecionada]

**Consumo adicional e benefício** [alternativa local, texto carregado sempre ou sob demanda, custo de atualizar e recuperar, evidência ou teste pendente]

**Situação no destino** [o que foi apenas localizado, inspecionado, instalado ou testado]

**Legislação e normas, se aplicável** [jurisdição, data do fato, ato, dispositivo, vigência, fonte oficial e revisor]

Para uma análise extensa, registre os detalhes no catálogo de skills do projeto e mantenha o link aqui. Se a busca não for necessária ou não estiver disponível, substitua a tabela pela justificativa.

## 5. Ferramentas, MCP e integrações

| Ferramenta e ambiente | Operação e dados permitidos | Validação e autorização | Se falhar ou repetir | Evidência ou pendência |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [ ] |

**Efeito externo sem confirmação** [como consultar o estado antes de repetir e quem decide em caso de dúvida]

**Credenciais** [apenas nomes lógicos, nunca valores]

## 6. Agentes e passagem de responsabilidade

| Papel | Entrada e contexto mínimo | O que pode alterar | Limite ou proibição | Entrega e destinatário |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | [ ] | [ ] |

- **Quem coordena, revisa e aprova** [pessoas ou agentes e limites de cada papel]
- **Motivo para separar agentes** [benefício verificável ou motivo para manter um único executor]
- **Transferência de controle** [origem → destino, quando transferir, quem fica responsável e quando devolver]
- **Conflitos e interrupção** [propriedade de arquivos, falha, limite de tentativas e escalonamento]

Use o registro de retomada no fim deste documento para passar a tarefa adiante.

## 7. Conhecimento externo e RAG

- **Pergunta que exige consulta e alternativa mais simples** [ ]
- **Fonte, versão, permissão de leitura, atualização e exclusão** [ ]
- **Busca, seleção, citação e resposta sem evidência ou com conflito** [ ]
- **Como avaliar recuperação, fidelidade e isolamento** [ ]

## 8. Ambiente de execução e controles

| Regra | Onde é aplicada | Comando ou verificação | O que foi observado | Ação se falhar |
| --- | --- | --- | --- | --- |
| [ ] | [ ] | [ ] | Não verificado | [ ] |

**Condições para iniciar** [dependências, ambiente isolado e acessos]

**Condições para concluir** [aceite, testes, revisão, documentação e aprovações pertinentes]

**Recuperação** [ponto de retorno, como desfazer e conferir o resultado]

## 9. Testes e rastreabilidade

Associe cada requisito da tabela de escopo a pelo menos uma tarefa e um teste. Registre ideias futuras separadamente até incluí-las na entrega. Acrescente linhas para erros, negativas de acesso e recuperação. Use uma linha por combinação e preserve os IDs quando um caso for compartilhado.

| Requisito | Tarefa | Teste | Cenário e resultado esperado | Evidência ou execução |
| --- | --- | --- | --- | --- |
| FR-01 | T-01 | CT-01 | [ ] | Não executado |
| NFR-01 | T-01 | CT-02 | [ ] | Não executado |

**Avaliação da IA, quando aplicável** [tarefa, referência, casos independentes, versão, métrica, limite, custo e ação se falhar]

**Eficiência por entrega aceita** [mesmos casos e critérios, antes e depois, tokens totais com tentativas e manutenção, aprovados e retrabalho. Sem dados, registrar “não medido”]

**Falhas críticas** [quais resultados impedem a liberação mesmo se a média for boa]

## 10. Segurança e operação

- **Acesso** [identidade × ação × dados × ambiente, isolamento por empresa e teste de negação]
- **Dados** [classificação, acesso mínimo, tratamento de conteúdo externo, logs sem segredos, retenção e descarte]
- **Ações críticas** [quem autoriza, onde o sistema verifica e qual registro comprova]
- **Operação** [limite de custo e latência, monitoramento, responsável pelo incidente e plano de retorno]
- **Se a IA ficar indisponível ou não houver informação suficiente** [comportamento seguro e encaminhamento]

## Decisões e pendências

| ID | Decisão ou pergunta | Estado e origem | Alternativa e impacto | Quem resolve e quando rever |
| --- | --- | --- | --- | --- |
| D-01 | [ ] | [ ] | [ ] | [ ] |

**Bloqueio e etapa afetada** [ ]

**O que libera essa etapa e o que pode continuar** [ ]

## Plano de entrega

| Tarefa | Entrega pequena e verificável | Dependências | Responsável | Andamento |
| --- | --- | --- | --- | --- |
| T-01 | [ ] | [ ] | [ ] | A iniciar |

**Primeira tarefa pronta para delegar** [preencher o pedido da seção 3 com os IDs acima]

**Decisão sobre o plano** [escopo aprovado, por quem e quando, ou em revisão]

**O que ainda falta implementar ou validar** [ ]

## Retomada da entrevista ou do desenvolvimento

- **Projeto, versão e fontes consultadas** [ ]
- **Decisão vigente, motivo, fonte e trabalho realizado** [ ]
- **Restrições e critérios que devem ser preservados** [IDs, regra substituída e referências a conferir]
- **O que mudou e quais IDs devem ser revistos** [ ]
- **Arquivos, evidências e verificações pendentes** [ ]
- **Responsável atual, próximo passo e pergunta em aberto** [ ]
