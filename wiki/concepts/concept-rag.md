---
title: "RAG"
type: concept
concept_type: concept
tags: [concept, llm, knowledge-management]
aliases: ["Retrieval-Augmented Generation", "Recuperação com Geração Aumentada"]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## O Que É

RAG (Retrieval-Augmented Generation) é a abordagem dominante para conectar LLMs a documentos externos. Ao receber uma pergunta, o sistema recupera chunks de texto relevantes de uma coleção indexada (geralmente via embeddings), os insere no contexto do LLM e gera uma resposta.

## Limitação Central

O LLM **redescobre o conhecimento do zero a cada query**. Não há acumulação. Perguntas que exigem síntese de múltiplos documentos exigem que o sistema encontre e conecte todos os fragmentos relevantes em tempo real — o que falha em perguntas sutis ou de alto nível.

## Exemplos de Sistemas RAG

- NotebookLM (Google)
- ChatGPT com upload de arquivos
- A maioria dos sistemas de "chat com seus documentos"

## Contraste com LLM Wiki

| Dimensão | RAG | [[LLM Wiki]] |
|----------|-----|-------------|
| Quando o conhecimento é processado | Em cada query | Uma vez, na ingestão |
| Acumulação | Nenhuma | Composta — cresce com cada fonte |
| Síntese de múltiplos documentos | Fraca (depende de recuperação perfeita) | Forte (já compilada na wiki) |
| Contradições | Não detectadas | Sinalizadas durante ingestão |
| Referências cruzadas | Implícitas (recuperação) | Explícitas (duplo colchete) |
| Infraestrutura | Embeddings, vector store | Arquivos markdown + git |

## Quando RAG Ainda Faz Sentido

- Coleções muito grandes (milhares de documentos) onde a wiki ficaria impraticável
- Documentos que mudam frequentemente e não valem o custo de re-ingestão
- Casos onde a recuperação de texto exato importa mais que síntese

## Conceitos Relacionados

- [[LLM Wiki]] — abordagem alternativa baseada em síntese incremental
- [[Ingestão Incremental]] — o mecanismo que diferencia LLM Wiki de RAG

## Fontes

- `raw/articles/llm-wiki.md`
