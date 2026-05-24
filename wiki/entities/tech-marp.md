---
title: "Marp"
type: entity
entity_type: technology
tags: [entity, technology]
aliases: ["Marp for VS Code"]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## Descrição

Marp é um formato e ecossistema para criar slides a partir de markdown. Existe como plugin no [[Obsidian]] e como extensão no VS Code.

## Papel no LLM Wiki

O LLM pode gerar apresentações diretamente a partir do conteúdo do wiki. Um slide deck em Marp é um arquivo `.md` com separadores de slide (`---`) e diretivas de tema.

Exemplo de uso: pedir ao LLM "gere slides sobre o projeto X" → LLM lê as páginas relevantes do wiki e produz um arquivo Marp pronto para apresentar.

## Quando Adotar

Opcional. Útil para apresentações de status de projetos, resumos de arquitetura, ou qualquer situação onde o conteúdo do wiki precise ser transformado em slides.

## Fontes

- `raw/articles/llm-wiki.md`
