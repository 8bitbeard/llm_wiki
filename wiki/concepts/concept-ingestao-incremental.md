---
title: "Ingestão Incremental"
type: concept
concept_type: concept
tags: [concept, llm-wiki, knowledge-management]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## O Que É

Ingestão incremental é o mecanismo central do [[LLM Wiki]]: cada novo documento-fonte é processado pelo LLM, que extrai conhecimento e o integra na wiki existente — não como um índice para busca futura, mas como atualização imediata das páginas existentes e criação de novas páginas.

O resultado é um artefato que **cresce e se aprofunda** a cada fonte adicionada.

## Como Funciona (neste vault)

1. Usuário deposita arquivo em `raw/`
2. `python scripts/wiki_tool.py scan` detecta a fonte como não-processada
3. LLM lê a fonte integralmente
4. LLM identifica entidades, conceitos, decisões e projetos mencionados
5. Para cada item: verifica se já existe página no wiki → integra ou cria
6. Adiciona cross-references (links duplo colchete) entre todas as páginas tocadas
7. Reconstrói `wiki/index.md`
8. Registra operação em `wiki/log.md`
9. Marca fonte como `processed: true`

**Uma única fonte pode tocar 10–15 páginas do wiki.**

## O Que Torna a Ingestão Valiosa

- **Integração, não duplicação**: se uma entidade já tem página, o novo conhecimento é fundido — não duplicado
- **Detecção de contradições**: se nova fonte contradiz afirmação existente, a contradição é sinalizada explicitamente
- **Síntese já feita**: perguntas futuras encontram conhecimento já sintetizado, não fragmentos brutos
- **Rastreabilidade**: toda afirmação no wiki aponta para a fonte raw de origem

## Diferença de Abordagem em Relação ao RAG

No [[RAG]], o processamento acontece em cada query. Na ingestão incremental, o processamento acontece **uma vez** na ingestão e o resultado é persistido. Queries subsequentes leem sínteses já construídas.

## Conceitos Relacionados

- [[LLM Wiki]] — o sistema que usa ingestão incremental como base
- [[RAG]] — abordagem contrastada
- [[Arquitetura do LLM Wiki]] — onde a ingestão se encaixa na arquitetura geral

## Fontes

- `raw/articles/llm-wiki.md`
