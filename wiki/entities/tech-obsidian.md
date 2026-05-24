---
title: "Obsidian"
type: entity
entity_type: technology
tags: [entity, technology, knowledge-management]
aliases: ["Obsidian MD"]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## Descrição

Obsidian é um editor de notas baseado em markdown que funciona sobre arquivos locais. No contexto do [[LLM Wiki]], é a interface de navegação do wiki para o usuário — o "IDE" onde o usuário lê, navega e explora o que o LLM escreve.

> *"Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."*

## Papel no LLM Wiki

- **Usuário:** navega, lê, segue links, visualiza o graph view
- **LLM:** escreve e edita os arquivos markdown diretamente
- O vault Obsidian é simplesmente um diretório de arquivos `.md` — o mesmo diretório que o LLM acessa via filesystem

## Funcionalidades Relevantes

**Graph View:** melhor forma de visualizar a forma do wiki — o que está conectado a quê, quais páginas são hubs, quais são órfãs. Links `[[...]]` entre páginas aparecem como arestas no grafo.

**Obsidian Web Clipper:** extensão de browser que converte artigos web em markdown. Útil para popular `raw/articles/` rapidamente.

**Dataview plugin:** executa queries sobre frontmatter YAML das páginas. Se o LLM adiciona campos como `tags`, `source_count`, `status`, o plugin pode gerar tabelas dinâmicas. Veja [[Dataview]].

**Marp plugin:** formato de slides baseado em markdown. Permite gerar apresentações diretamente do conteúdo wiki. Veja [[Marp]].

**Download de imagens locais:** em Settings → Files and links, configurar pasta de attachments para `raw/assets/`. Após clicar uma página, hotkey baixa todas as imagens localmente — útil para que o LLM possa referenciá-las sem depender de URLs externos.

## Links Wiki (`[[...]]`)

Obsidian usa a sintaxe de duplo colchete `[[Título da Página]]` para links internos — esses links formam o grafo de conhecimento. O LLM deve usar esta sintaxe (não links markdown `[texto](caminho)`) para que o Obsidian reconheça as conexões.

## Conceitos Relacionados

- [[LLM Wiki]] — o sistema que usa Obsidian como interface de navegação
- [[Dataview]] — plugin Obsidian para queries sobre frontmatter
- [[Marp]] — plugin/formato de slides para Obsidian
- [[qmd]] — motor de busca externo que complementa o Obsidian

## Fontes

- `raw/articles/llm-wiki.md`
