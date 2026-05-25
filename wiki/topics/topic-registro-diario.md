---
title: "Registro Diário de Trabalho"
type: topic
tags: [topic, daily, workflow]
created: 2026-05-24
updated: 2026-05-24
source_count: 0
---

## Visão Geral

O registro diário é a camada raw do [[LLM Wiki]] dedicada ao fluxo de trabalho cotidiano. Cada dia de trabalho tem um arquivo em `raw/daily/YYYY-MM-DD.md` onde o usuário registra o que fez e o que planeja fazer — a fonte de verdade para a daily standup.

O LLM ingere essas entradas e as acumula em sumários mensais, mantendo o histórico acessível sem criar uma explosão de páginas.

## Como Usar

### Criando a entrada do dia

```bash
cp schema/templates/daily.md raw/daily/$(date +%Y-%m-%d).md
```

Abra o arquivo e preencha as três seções:
- **O que fiz** — o que foi concluído/avançado desde ontem
- **O que farei hoje** — compromissos do dia atual
- **Impedimentos** — bloqueios, dependências pendentes

### Obtendo o status para standup

```bash
python scripts/wiki_tool.py daily
```

Retorna imediatamente o sumário formatado de ontem e hoje — sem precisar do LLM. Útil para consultar antes ou durante a daily.

Ou peça ao LLM: **"me dê meu status do dia"** — o LLM executa o comando acima e enriquece com contexto dos projetos do wiki.

## Estrutura de Acumulação

As entradas daily NÃO geram uma página wiki por dia. Em vez disso, o LLM as acumula em:

- `wiki/topics/topic-atividades-YYYY-MM.md` — sumário mensal com subseção por dia
- Páginas de projetos relevantes — atualiza a seção de progresso com atividade do dia

Isso mantém o wiki enxuto e a história acessível por mês.

## Formato de Output do Standup

```
=== Status para Daily Standup — YYYY-MM-DD ===

📅 ONTEM (YYYY-MM-DD)
  • [item 1 feito]
  • [item 2 feito]

📋 HOJE (YYYY-MM-DD)
  • [item 1 planejado]
  • [item 2 planejado]

⚠ IMPEDIMENTOS
  • [bloqueio se houver]
```

## Integração com Projetos

Ao mencionar um projeto na entrada daily, use o nome exato que aparece em `wiki/projects/` para facilitar a ingestão. Exemplo: "Trabalhei no Projeto Alpha — implementei X".

O LLM, ao ingerir, atualiza automaticamente a página `[[Projeto Alpha]]` com a atividade do dia.

## Conceitos Relacionados

- [[LLM Wiki]] — o sistema que abriga o registro diário
- [[Ingestão Incremental]] — como as entradas daily se acumulam no wiki

## Sumários Mensais

- (aparecerão aqui conforme os meses forem ingeridos)
