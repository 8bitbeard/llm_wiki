---
title: "Arquitetura do LLM Wiki"
type: topic
tags: [topic, arquitetura, llm-wiki]
created: 2026-05-24
updated: 2026-05-24
source_count: 1
---

## Visão Geral

A arquitetura do [[LLM Wiki]] tem três camadas com responsabilidades distintas. O princípio central é que cada camada tem um dono claro e regras de acesso bem definidas.

## Camada 1 — Raw Sources (`raw/`)

**Dono:** o usuário. **LLM:** só lê, nunca modifica.

- Coleção curada de documentos-fonte: artigos, papers, documentação, reuniões, repositórios
- São a **fonte de verdade** imutável
- O LLM lê e extrai, mas nunca altera o conteúdo
- Organizados por tipo para facilitar o scan de pendentes

**Subpastas neste vault:**

| Pasta | Conteúdo |
|-------|----------|
| `raw/docs/` | Documentação técnica, specs, RFCs, ADRs existentes |
| `raw/meetings/` | Transcrições e notas de reuniões |
| `raw/articles/` | Artigos externos, papers, posts de blog |
| `raw/projects/` | Briefings de projetos, PRDs, planos |
| `raw/repos/` | READMEs e contexto de repositórios |
| `raw/standards/` | Padrões e convenções da empresa |

## Camada 2 — Wiki (`wiki/`)

**Dono:** o LLM. **Usuário:** lê, navega, usa como referência.

- Coleção de arquivos markdown gerados e mantidos pelo LLM
- Estruturada, interligada, com front matter YAML em toda página
- Atualizada a cada ingestão de fonte nova
- Dois arquivos especiais: `index.md` (catálogo por categoria) e `log.md` (histórico cronológico)

**Subcategorias:**

| Pasta | Conteúdo |
|-------|----------|
| `wiki/entities/` | Pessoas, sistemas, serviços, times, tecnologias |
| `wiki/concepts/` | Padrões técnicos, padrões da empresa, conceitos de engenharia |
| `wiki/decisions/` | Decisões arquiteturais (ADRs) |
| `wiki/topics/` | Sínteses, análises, visões gerais por tema |
| `wiki/projects/` | Rastreamento de projetos e iniciativas |

## Camada 3 — Schema (`schema/`)

**Dono:** usuário + LLM, co-evoluem juntos.

- Documento principal: `CLAUDE.md` (a "constituição")
- Define: estrutura do vault, workflows, convenções, regras inegociáveis
- Referenciado pelo LLM no início de cada sessão
- Evolui conforme o domínio e as preferências do usuário se tornam mais claros

**Arquivos de schema:**

| Arquivo | Propósito |
|---------|-----------|
| `CLAUDE.md` | Ponto de entrada; regras, workflows, referências |
| `schema/frontmatter.md` | Campos YAML obrigatórios por tipo de página |
| `schema/naming.md` | Convenções de nomenclatura de arquivos e títulos |
| `schema/workflows.md` | Guias detalhados de ingest, query, lint, maintain |
| `schema/templates/` | Templates por tipo de página |

## Fluxo de Dados

```
Usuário deposita em raw/ → LLM lê (sem modificar)
    → Extrai entidades, conceitos, decisões
    → Integra/cria páginas em wiki/
    → Atualiza wiki/index.md
    → Registra em wiki/log.md
    → wiki/ fica mais rico
```

## Ferramentas de Suporte

- `scripts/wiki_tool.py` — CLI para operações: scan, build-index, search, lint, audit, stats, log
- Git — controle de versão do vault completo (save points antes de grandes operações)
- [[Obsidian]] — interface de navegação do wiki para o usuário

## Decisões de Design Relevantes

A separação imutável entre `raw/` e `wiki/` é intencional: garante rastreabilidade (toda afirmação wiki aponta para uma fonte), segurança (operações erradas do LLM nunca corrompem as fontes originais) e permite re-ingestão se o schema mudar.

## Fontes

- `raw/articles/llm-wiki.md`
