# Guia de uso · Arquiteto de Projetos com IA

[Início](../README.md) · [Baixar a skill](https://github.com/contatohairplace-commits/configure-project-ai/raw/refs/heads/main/dist/configure-project-ai.zip) · [PDF para compartilhar](Guia-configure-project-ai.pdf)

Uma skill é um conjunto de instruções, modelos e ferramentas que orienta uma IA. Esta ajuda a planejar um projeto de software, escolher recursos e deixar claro o que precisa ser construído e como conferir o resultado.

## 1. Instale onde for trabalhar

Use **um** dos caminhos abaixo. A instalação depende do ambiente. Colar o endereço em um chat que apenas lê páginas permite consultar o conteúdo, mas não garante instalação nem memória persistente.

### Claude na web

1. [Baixe o ZIP da skill](https://github.com/contatohairplace-commits/configure-project-ai/raw/refs/heads/main/dist/configure-project-ai.zip) e mantenha-o compactado.
2. Abra [Plugins no Claude](https://claude.ai/plugins). Em **Add**, selecione **Upload plugin** e envie o ZIP. Se a tela mostrar **Customize**, acesse **Skills → + → Create skill → Upload a skill**.
3. Confira se `configure-project-ai` está disponível e habilitada. Se o envio estiver bloqueado, verifique as permissões da sua organização.
4. Abra uma conversa e use o pedido da seção 2.

### Claude Code

Extraia o ZIP. Copie a pasta inteira `configure-project-ai` para **um** dos destinos.

| Alcance | Caminho final do arquivo principal |
| --- | --- |
| Apenas o projeto | `.claude/skills/configure-project-ai/SKILL.md` |
| Seus projetos locais | `~/.claude/skills/configure-project-ai/SKILL.md` |

No Windows, `~` representa sua pasta de usuário. Mantenha `assets`, `references` e `scripts` ao lado de `SKILL.md`. Abra o Claude Code na pasta do projeto e escreva `/configure-project-ai` seguido do pedido.

### Codex

Se o instalador de skills estiver disponível, copie a mensagem inteira em uma conversa com acesso ao GitHub.

```text
Use o instalador de skills para instalar configure-project-ai a partir de
https://github.com/contatohairplace-commits/configure-project-ai/tree/main/skills/configure-project-ai
Confira o arquivo SKILL.md e as pastas assets, references e scripts. Se já existir uma cópia, preserve minhas alterações e mostre as diferenças.
```

Também é possível extrair a pasta da skill em `.agents/skills/` na raiz do projeto para o Codex local. Confirme o caminho `.agents/skills/configure-project-ai/SKILL.md`. Abra uma nova conversa e comece com `$configure-project-ai`.

### Outros assistentes

Se o ambiente aceitar o padrão Agent Skills, siga a instalação por pasta ou ZIP que ele documentar. Se aceitar apenas anexos, envie as instruções e os arquivos relevantes e peça que a IA os use na conversa. Sem acesso a arquivos, você também pode copiar o [modelo em branco](../skills/configure-project-ai/assets/PROJECT.template.md).

**Teste de instalação.** Peça “Use configure-project-ai para entregar somente o modelo em branco, sem entrevista”. Confira se aparecem os dez pilares e a seção de retomada. Se a IA não localizar a skill, confira o nome, o ambiente, a ativação e se existe uma pasta duplicada entre o diretório da skill e o arquivo principal.

## 2. Faça seu primeiro pedido

> Use configure-project-ai. Quero um sistema de compras para obras. A pessoa da obra solicita materiais e o responsável aprova. Hoje usamos uma planilha. Faça uma pergunta por vez, explique sua recomendação e produza um plano com a primeira tarefa e um teste. Por enquanto, só analise.

Responda com exemplos reais sem dados sensíveis. Se uma decisão estiver aberta, escreva “Ainda não sei, recomende a opção mais simples e explique quando precisaremos mudá-la”. A skill pode avançar com uma proposta e identificar a decisão que depende de você.

## 3. Entenda os dez pilares

Os pilares são assuntos que o plano deve cobrir. Uma resposta pode resolver vários de uma vez.

| Pilar | Pergunta que orienta a decisão | Exemplo de compras |
| --- | --- | --- |
| 01 · Especificação | O que precisa acontecer para aceitar a entrega? | Um pedido aprovado registra quem decidiu. |
| 02 · Arquitetura e contexto | Onde estão os dados válidos e o que consultar primeiro? | Conferir o cadastro de pessoas e o vínculo com a obra. |
| 03 · Prompts | Como pedir uma tarefa sem deixar o escopo em aberto? | Pedir só o teste da aprovação, sem alterar pagamentos. |
| 04 · Skills | Qual procedimento vale reaproveitar? | Verificar se já existe suporte ao modelo de planilha. |
| 05 · Ferramentas e MCP | Que integrações e permissões são necessárias? | Consultar o cadastro com acesso de leitura. MCP é uma forma de conectar ferramentas à IA. |
| 06 · Agentes e passagem de tarefa | Quem executa, revisa e assume a próxima ação? | Um responsável prepara o teste e outro valida a regra. |
| 07 · Conhecimento e RAG | Quando recuperar trechos de uma fonte para responder? | Buscar a cláusula vigente da política de compras e citar a versão. |
| 08 · Ambiente e controles | Onde testar e como desfazer mudanças? | Usar dados fictícios em ambiente isolado. |
| 09 · Testes e avaliações | Como provar que funciona e detectar regressões? | Testar um aprovador válido e uma tentativa de autoaprovação. |
| 10 · Segurança e operação | Quem pode fazer o quê e como acompanhar falhas? | Bloquear acesso entre empresas e registrar recusas. |

## 4. Veja uma decisão virar teste

**Pergunta da IA** — Quem solicitou pode aprovar com uma segunda conta?

**Resposta fictícia** — Não. Precisa ser outra pessoa habilitada da mesma empresa.

| Registro | Resultado esperado |
| --- | --- |
| D-01 · Decisão | A restrição vale para a pessoa, mesmo com logins diferentes. |
| FR-01 · Requisito | Só uma pessoa distinta e autorizada pode aprovar. |
| T-01 · Primeira tarefa | Preparar dois cadastros fictícios da mesma pessoa e um de outro aprovador. |
| CT-01 · Negativa | A segunda conta do solicitante recebe uma recusa. O pedido permanece pendente. |
| CT-02 · Sucesso | Outro aprovador autorizado confirma. O pedido muda de estado e registra o responsável. |
| Pendente | Identificar a fonte confiável que liga as contas à pessoa. Ambos os testes ainda precisam ser executados. |

Peça que a IA separe o que foi decidido do que já existe no sistema. Depois da revisão, indique um destino e autorize a gravação dos documentos desejados.

> Gere PROJECT.md com escopo, requisito, tarefa e testes. Crie um AGENTS.md curto com fontes, limites e verificações. Preserve as decisões existentes. Não altere o código da aplicação.

## 5. Pesquise recursos e economize contexto

> Compare o que já temos com alternativas de memória no GitHub. Verifique o SKILL.md de cada finalista, permissões, licença, manutenção e o que ela carrega em cada sessão. Recomende a opção mais simples que preserve as decisões e proponha um teste sem instalar nada.

A busca depende de acesso ao GitHub ou à web. Sem acesso, a skill apresenta consultas para repetir depois. Para legislação, confira o órgão, o texto oficial, a jurisdição e a vigência antes de automatizar a regra. Não envie credenciais, contratos ou dados privados à pesquisa pública.

Ao medir eficiência, use o mesmo conjunto de tarefas e os mesmos critérios. Some entradas, saídas, tentativas e manutenção de memória sem duplicar parcelas. Divida pelas entregas aprovadas. Uma falha crítica ou perda de qualidade invalida a alternativa. Sem dados de uso, registre “consumo não medido”.

## 6. Pause e continue em outro computador

1. Antes de sair, peça “Registre a decisão vigente, a fonte, os testes pendentes e a próxima ação na seção de retomada”.
2. Salve o registro no projeto autorizado. O repositório público da skill deve conter só os materiais genéricos.
3. No outro computador, instale a skill se necessário e abra o projeto com o registro atualizado. O link da skill não transfere sua conversa nem os arquivos privados.
4. Peça “Retome por D-01 e FR-01. Confira o que mudou e explique como validar CT-01 e CT-02 antes de implementar”.

## Utilitários opcionais

Com Python 3.9 ou mais recente, a partir da raiz do repositório da skill, substitua `CAMINHO/PROJECT.md` pelo plano local. No Windows, `py` pode substituir `python`.

```shell
python skills/configure-project-ai/scripts/context.py "CAMINHO/PROJECT.md"
python skills/configure-project-ai/scripts/context.py "CAMINHO/PROJECT.md" 10 Decisões Retomada
python skills/configure-project-ai/scripts/check_blueprint.py "CAMINHO/PROJECT.md"
```

O primeiro comando lista as seções do Markdown. O segundo lê somente os títulos selecionados e seus conteúdos. O terceiro verifica a estrutura das quatro tabelas padrão. A aprovação dos requisitos e a execução dos testes precisam de evidência própria.

**Referências de instalação** · [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://developers.openai.com/codex/skills/) · [Instalador do Codex](https://github.com/openai/skills) · [Padrão Agent Skills](https://agentskills.io/specification)
