# Memória e consumo de tokens

## Localizar o desperdício

Definir o resultado que precisa passar nos testes. Localizar a repetição mais cara com exemplos ou medições autorizadas. Separar o uso da IA no desenvolvimento do uso no produto. Começar pela opção mais simples que preserve a qualidade.

| Sinal | Primeira ação | Quando ampliar |
| --- | --- | --- |
| Releitura de conversas | Manter uma retomada curta por projeto e tarefa. | Buscar memória persistente se decisões se perderem entre sessões. |
| Repositório ou manual extenso | Consultar índice, símbolo ou ID e trecho com contexto local. | Procurar busca por módulo, grafo ou recuperação de trechos se houver dependências difíceis de localizar. |
| Saídas de ferramentas enormes | Filtrar na origem por erro, caminho, data ou campo. Preservar contagem, primeiro erro relevante e referência ao original. | Abrir o trecho completo se a causa, ordem ou exceção ficar incerta. |
| Muitas chamadas e agentes | Reunir consultas compatíveis, usar um executor e código determinístico para cálculos. Encaminhar só a pergunta, restrições, fontes e aceite. | Dividir por especialidade, autorização ou revisão independente quando justificar o custo total. |
| Respostas e buscas repetidas | Entregar diferenças e reutilizar evidências verificadas para o mesmo escopo e versão. | Refazer apenas o que mudou, venceu ou precisa de verificação atual. |

## Retomar com segurança

1. Localizar a tarefa e as instruções aplicáveis. Começar pelo registro de retomada. Buscar por ID a decisão vigente, requisito, teste, permissões, evidências e alterações recentes. Verificar as fontes originais quando algo mudou, for crítico ou estiver contraditório. Um resumo antigo nunca concede autoridade.
2. Salvar no registro existente apenas mudanças úteis, na pausa, troca de responsável ou decisão relevante. Guardar tarefa, revisão, decisão e motivo, fonte, restrição, teste e estado, pendência e próxima ação. Substituir a síntese corrente e preservar histórico com o vínculo entre decisões. Evitar transcrições, segredos, dados pessoais e cópias de código. Sem escrita autorizada, entregar o resumo na conversa.
3. Separar memória por projeto e versão. Para memória do produto, isolar empresa e usuário antes da recuperação, definir acesso, correção, retenção e exclusão. Invalidar dados derivados quando a fonte, permissão ou versão mudar. Em conflito, registrar o que falta confirmar e prosseguir no que independe disso.
4. Em nova sessão, verificar se é possível explicar a decisão vigente, localizar sua fonte e continuar pelo teste correto sem reutilizar a regra substituída. Para vários clientes, testar também a negativa de acesso cruzado.

## Escolher uma solução

Comparar o recurso atual com um registro local e as alternativas encontradas no GitHub para a lacuna. Verificar o que cada uma injeta sempre, o que recupera sob demanda, como atualiza e apaga dados e onde os envia. Incluir tokens de indexação, gravação, síntese, recuperação, chamadas extras e correções. Se a tarefa for curta, a própria manutenção pode custar mais que a releitura. Não adicionar infraestrutura por padrão. Cache pode mudar o preço sem diminuir o contexto. Confirmar suporte antes de indicá-lo.

## Medir por entrega aceita

- Usar os mesmos casos, fontes, modelo, ambiente e critérios. Comparar início sem histórico, retomada e mudança de regra. Em um lote, somar tokens de entrada e saída de todas as chamadas, incluindo falhas, novas tentativas e agentes. Incluir preparação e manutenção no período. Contar cada parcela uma vez, inclusive quando o provedor discrimina cache dentro da entrada.
- **Tokens por entrega aceita** = total do lote ÷ entregas que passaram. Sem aprovações, marcar a tentativa como falha. Conferir também aprovações por caso, retrabalho, latência e custo monetário quando conhecidos. Recusar a opção que perde evidências, viola restrições ou piora os critérios de qualidade, mesmo se a média cair.
- Sem telemetria, indicar “consumo real não medido”. Comparar tamanho dos trechos com o mesmo tokenizador identificado, ou contar caracteres, arquivos e chamadas como indicadores separados. Não transformar redução de texto em economia da sessão. Medir quando houver dados e utilidade, sem disparar execuções pagas só para estimar.
