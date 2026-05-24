---
title: "Dataview"
type: entity
entity_type: technology
tags: [entity, technology]
aliases: ["Obsidian Dataview"]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## Descrição

Dataview é um plugin do [[Obsidian]] que permite executar queries sobre o frontmatter YAML das notas. Funciona como um banco de dados leve sobre o vault.

## Papel no LLM Wiki

Se o LLM adiciona frontmatter estruturado às páginas wiki (campos como `tags`, `source_count`, `status`, `updated`), o Dataview pode gerar:
- Tabelas dinâmicas de todos os projetos ativos
- Listas de páginas por tag ou tipo
- Contagens e métricas do vault

Exemplo de query Dataview:
```dataview
TABLE status, updated FROM "wiki/projects" WHERE status = "active"
```

## Quando Adotar

É opcional e só agrega valor se o usuário quiser visualizações dinâmicas dentro do Obsidian. O `wiki_tool.py stats` cobre as métricas básicas via CLI.

## Fontes

- `raw/articles/llm-wiki.md`
