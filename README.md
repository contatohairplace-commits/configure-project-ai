# Arquiteto de Projetos com IA

**Transforme uma ideia em uma primeira tarefa que sua equipe consegue testar.** A skill `configure-project-ai` entrevista você em português, examina o que o projeto já tem e organiza as decisões para que outra pessoa ou IA consiga continuar.

[Baixar a skill em ZIP](https://github.com/contatohairplace-commits/configure-project-ai/raw/refs/heads/main/dist/configure-project-ai.zip) · [Como instalar e usar](docs/GUIA.md) · [Guia em PDF](docs/Guia-configure-project-ai.pdf) · [Modelo preenchível](skills/configure-project-ai/assets/PROJECT.template.md)

![Fluxo da skill. O usuário descreve o objetivo. A IA esclarece o que falta, reaproveita recursos existentes ou pesquisa alternativas no GitHub e entrega um plano com tarefa, teste e registro de retomada.](docs/Fluxo-configure-project-ai.png)

## Experimente

Após [instalar](docs/GUIA.md), abra uma conversa e cole este pedido.

> Use configure-project-ai. Quero que uma obra solicite materiais e que outra pessoa aprove o pedido. Faça uma pergunta por vez. Antes de escrever código, proponha o primeiro fluxo, o teste de aprovação e o que registrar para retomar amanhã.

Uma pergunta decisiva seria *“Se a pessoa que solicitou também tiver um perfil de aprovador, ela pode aprovar o próprio pedido?”* A resposta muda a regra de acesso e o teste necessário.

## Como funciona, ponto a ponto

1. **Você descreve o resultado.** Pode começar com uma frase, um projeto existente ou o registro de uma sessão anterior.
2. **A IA esclarece as decisões.** Examina apenas as fontes autorizadas. Pergunta o que afeta a solução e explica a recomendação, o motivo e o principal limite.
3. **A IA escolhe recursos.** Reaproveita o que funciona. Se houver lacunas e acesso à pesquisa, compara alternativas no GitHub, incluindo memória, interface, documentos e testes. Informa licença, riscos e como experimentar. A pesquisa não instala terceiros.
4. **A equipe recebe um plano.** A skill liga cada requisito a uma tarefa e a um teste. Separa decisões confirmadas de propostas e evidencia o que ainda precisa ser verificado.
5. **O trabalho pode continuar.** Um registro curto indica a decisão vigente, fontes, pendências e próximo passo. Na retomada, a IA abre outros trechos quando alguma regra mudou ou faltam evidências.

## O que você pode pedir

| Quero… | Comece com… |
| --- | --- |
| Planejar do zero | “Conduza a entrevista dos dez pilares, uma decisão por vez.” |
| Revisar um sistema | “Leia as instruções e os testes deste módulo. Mostre os três riscos mais importantes, sem alterar arquivos.” |
| Escolher skills | “Busque no GitHub opções para preencher planilhas preservando as fórmulas. Compare com o que já tenho.” |
| Reduzir tokens | “Compare a releitura do histórico com um resumo de retomada. Inclua manutenção e tentativas por tarefa aprovada.” |
| Continuar amanhã | “Retome pelo último registro. Confira decisões alteradas e indique o próximo teste.” |
| Preencher à mão | “Entregue somente o modelo em branco.” |

## Para compartilhar

Envie o link abaixo. Quem receber escolhe o método de instalação no guia. O ZIP do botão **Code** contém o repositório inteiro. Para importar só a skill, use o link **Baixar a skill em ZIP** no topo.

```text
https://github.com/contatohairplace-commits/configure-project-ai
```

## Materiais

- [Guia de instalação, dez pilares e exemplo de compras](docs/GUIA.md)
- [Instruções da skill](skills/configure-project-ai/SKILL.md) e [modelo de catálogo](skills/configure-project-ai/assets/SKILLS.template.md)
- [Exemplo de manutenção sem conexão](skills/configure-project-ai/references/example.md)
- [Estratégia de memória e consumo de tokens](skills/configure-project-ai/references/efficiency.md)

Para atualizar a distribuição após editar a skill, rode `python tools/package.py` e depois `python tools/package.py --check` na raiz, com Python 3.9 ou mais recente.

[Licença MIT](LICENSE) · As ferramentas externas citadas têm termos próprios.
