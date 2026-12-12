# Copilot KB

Responde perguntas sobre a base de conhecimento do produto **sempre com a fonte** — e
admite quando não sabe.

## Problema

Times de suporte gastam 20–40% do dia respondendo as mesmas dúvidas (limite de Pix,
prazo de chargeback, documentos de onboarding) procurando em PDF, Notion e histórico de
conversa. Um chatbot que inventa resposta é pior que nenhum: gera retrabalho e risco
regulatório.

**Usuário:** suporte/CS de uma fintech ou SaaS B2B.

## Princípios do projeto

- **Resposta extrativa antes de generativa**: sem baseline determinístico não se mede
  ganho de LLM nenhum.
- **Citação é contrato**: resposta sem `fonte#trecho` não é resposta.
- **Abstenção é feature**: fora da base, "não encontrei" — nunca invenção.
- **Eval manda**: toda mudança de qualidade tem número antes/depois.

## Estado

Esqueleto inicial. O backlog completo (21 tarefas em 5 épicos) vive no Taskosaur,
projeto `Copilot KB — RAG com Citação (Python)`. Este repositório recebe o código
conforme os cards avançam.

## Rodando

```bash
python -m copilot --version
python -m unittest discover -s tests -v
```

## Estrutura

```
copilot/          # pacote (stdlib primeiro; dependências só com justificativa)
tests/            # unittest
docs/updates/     # uma doc por atualização, com diagrama
.github/workflows # CI
```

## Métricas de sucesso

- % de respostas com fonte correta (golden set)
- taxa de abstenção correta fora da base
- custo e latência por resposta (quando houver LLM)
- horas de suporte economizadas no design partner
