# Exemplo fictício de uma decisão até a evidência

## Uma manutenção registrada sem sinal

O encarregado informa que a conexão cai depois de tocar em “Concluir”. A oficina às vezes recebe o mesmo serviço duas vezes. O sistema já usa uma API e guarda rascunhos no aparelho. A equipe usa IA apenas para desenvolver.

**Próxima pergunta** — “Se a conexão cair depois do envio, a equipe pode deixar o serviço como ‘aguardando confirmação’ até o aparelho consultar o servidor?”

**Recomendação** — Manter um identificador estável por conclusão e permitir que o servidor reconheça um reenvio. O aplicativo terá de exibir a confirmação pendente. Se a equipe precisar registrar vários serviços sem rede, estudar também uma fila local persistente e resolução de conflitos.

Suponha que o encarregado tenha aceitado a confirmação pendente. A forma de evitar a duplicação ainda é uma proposta técnica.

## Trecho do plano

- **D-01 · Confirmado** — Mostrar “aguardando confirmação” enquanto o resultado for incerto. Origem no requisito do encarregado. Verificação da interface pendente.
- **D-02 · Proposto** — Reutilizar o identificador da operação no reenvio e aplicar unicidade por empresa e operação no servidor. Rever se houver mais de um dispositivo concluindo o mesmo serviço. Um identificador por tentativa não evita duplicidade.
- **FR-01** — Dada uma conclusão gravada cuja resposta se perdeu, quando o aparelho reenviar a mesma operação, então o histórico exibirá um único serviço e indicará a confirmação.
- **T-01** — Cobrir a confirmação do mesmo registro em ambiente de teste. Manter o cadastro e a cobrança fora do escopo. Usar dados sintéticos.
- **CT-01** — Concluir com rede disponível. Esperar um registro confirmado.
- **CT-02** — Simular perda da resposta após gravação e repetir a mesma operação. Esperar o mesmo identificador e um único registro.
- **CT-03** — Tentar consultar a operação com usuário de outra empresa. Esperar acesso negado sem revelar os dados da operação.

**Situação dos testes** — Casos planejados. Nenhuma execução observada. A evidência esperada inclui estado da interface, quantidade de registros e resposta da API sem dados pessoais.

## Pedido de trabalho

> Em T-01, prepare os casos CT-01 a CT-03 para FR-01. Consulte o contrato da API e as regras de acesso existentes. Restrinja a alteração aos testes de confirmação em ambiente isolado. Registre quais testes rodaram e o resultado de cada um. Se o contrato não permitir reconhecer um reenvio, descreva a lacuna e devolva D-02 ao responsável pela API antes de alterar o contrato.

## Retomada possível

T-01 está com a pessoa responsável pelos testes. D-01 está confirmada. D-02 aguarda análise do contrato. A próxima ação é identificar se o servidor já aceita uma chave estável por operação. Os testes ainda não foram executados. Se o desenho precisar mudar, atualizar FR-01 e CT-02 antes de implementar.

O fluxo usa um executor com revisão do responsável pela API. Os dados vêm da própria operação, então uma base de busca semântica não traria benefício a esta tarefa.
