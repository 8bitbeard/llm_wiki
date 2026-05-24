---
title: "qmd"
type: entity
entity_type: technology
tags: [entity, technology, search]
aliases: []
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## Descrição

qmd é um motor de busca local para arquivos markdown com busca híbrida (BM25 + vector search) e re-ranking via LLM. Projetado especificamente para operar sobre wikis markdown.

Repositório: https://github.com/tobi/qmd

## Papel no LLM Wiki

À medida que o wiki cresce (centenas de páginas), o `wiki/index.md` como único mecanismo de navegação começa a ser insuficiente. O qmd adiciona busca semântica ao vault.

**Duas interfaces:**
- **CLI** — o LLM pode executar buscas via `shell out` para o qmd
- **MCP server** — o LLM usa qmd como ferramenta nativa (sem subprocess)

## Quando Faz Sentido Adotar

A fonte original recomenda: em pequena escala (~100 fontes, centenas de páginas) o `wiki/index.md` é suficiente. O qmd torna-se relevante quando a busca full-text simples do `wiki_tool.py search` deixa de encontrar conexões sutis.

## Alternativa Atual

O `scripts/wiki_tool.py search` implementa busca full-text simples (contagem de ocorrências de termos). É suficiente para o volume atual do vault.

## Conceitos Relacionados

- [[LLM Wiki]] — sistema que pode ser complementado pelo qmd
- [[Obsidian]] — interface de navegação que o qmd complementa

## Fontes

- `raw/articles/llm-wiki.md`
