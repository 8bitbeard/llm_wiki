---
title: "LLM Wiki"
type: topic
tags: [topic, knowledge-management, llm]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## Visão Geral

LLM Wiki é um padrão para construir bases de conhecimento pessoais usando LLMs. Em vez de reprocessar documentos brutos a cada pergunta (como no [[RAG]]), o LLM **constrói e mantém incrementalmente uma wiki persistente** — uma coleção estruturada e interligada de arquivos markdown que fica entre o usuário e as fontes brutas.

A wiki é um **artefato acumulativo**: as conexões já estão lá, as contradições já foram sinalizadas, a síntese já reflete tudo que foi lido. A cada nova fonte ou pergunta, o conhecimento se aprofunda.

## A Diferença Central em Relação ao RAG

| Abordagem | O que o LLM faz | Acumulação |
|-----------|----------------|------------|
| [[RAG]] | Recupera chunks, gera resposta, esquece | Nenhuma — redescobre a cada query |
| LLM Wiki | Lê, extrai, integra na wiki estruturada | Composta — cada fonte enriquece o todo |

## Arquitetura (3 Camadas)

```
raw/     ← Fontes brutas (imutáveis — LLM só lê)
wiki/    ← Wiki gerada e mantida pelo LLM
schema/  ← Constituição: estrutura, convenções, workflows
```

Veja [[Arquitetura do LLM Wiki]] para detalhes completos.

## Operações Fundamentais

### Ingest
O LLM lê uma nova fonte, extrai informações-chave e integra na wiki existente — atualizando páginas de entidades, conceitos, tópicos e registrando no log. Uma única fonte pode tocar 10–15 páginas.

### Query
O LLM lê o `wiki/index.md` para encontrar páginas relevantes, sintetiza uma resposta com citações. Boas respostas são salvas de volta na wiki como novas páginas — as explorações também acumulam.

### Lint
Health-check periódico: contradições entre páginas, afirmações desatualizadas, páginas órfãs, conceitos sem página própria, lacunas de conhecimento.

## Por Que Funciona

A parte tediosa de manter uma base de conhecimento não é a leitura ou o pensamento — é o **bookkeeping**: atualizar referências cruzadas, manter sumários atualizados, notar quando novos dados contradizem afirmações antigas. Humanos abandonam wikis porque o custo de manutenção cresce mais rápido que o valor. LLMs não se entediam e podem tocar 15 arquivos em uma passagem.

> *"The human's job is to curate sources, direct the analysis, ask good questions, and think about what it all means. The LLM's job is everything else."*

## Referência Histórica

O conceito tem parentesco espiritual com o [[Memex]] de Vannevar Bush (1945) — um repositório de conhecimento pessoal e curado com trilhas associativas entre documentos. O que Bush não resolveu foi quem faz a manutenção. O LLM resolve isso.

## Conceitos Relacionados

- [[RAG]] — abordagem contrastada; LLM Wiki supera RAG em síntese e acumulação
- [[Ingestão Incremental]] — o mecanismo central de acumulação de conhecimento
- [[Memex]] — precursor histórico conceitual
- [[Registro Diário de Trabalho]] — extensão do LLM Wiki para tracking de trabalho cotidiano e standups

## Tecnologias do Ecossistema

- [[Obsidian]] — IDE do wiki; o humano navega, o LLM escreve
- [[qmd]] — motor de busca local para markdown (BM25/vector + LLM re-ranking)
- [[Marp]] — formato de slides baseado em markdown, gerado direto do wiki
- [[Dataview]] — plugin Obsidian para queries sobre frontmatter YAML

## Fontes

- `raw/articles/llm-wiki.md`
