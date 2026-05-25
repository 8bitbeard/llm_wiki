# Convenções de Front Matter YAML

Todo arquivo no `wiki/` DEVE ter front matter YAML válido no topo. Arquivos sem front matter são inválidos e serão sinalizados pelo lint.

---

## Schema por Tipo de Página

### Fonte (wiki/*/source-*.md ou sumários de raw)

```yaml
---
title: "Título da fonte"
type: source
source_path: "raw/docs/nome-do-arquivo.md"
source_type: doc | meeting | article | project | repo | standard
date_ingested: YYYY-MM-DD
date_source: YYYY-MM-DD  # data original do documento, se conhecida
tags: [source, <domínio>]
related_entities: ["[[Nome da Entidade]]"]
related_projects: ["[[Nome do Projeto]]"]
related_decisions: ["[[ID-ADR]]"]
processed: true
---
```

### Entidade (wiki/entities/)

```yaml
---
title: "Nome da Entidade"
type: entity
entity_type: person | system | team | technology
tags: [entity, <entity_type>]
aliases: []           # nomes alternativos / siglas
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_count: N       # número de fontes que mencionam esta entidade
---
```

### Conceito (wiki/concepts/)

```yaml
---
title: "Nome do Conceito"
type: concept
concept_type: pattern | standard | concept
tags: [concept, <concept_type>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_count: N
---
```

### Decisão (wiki/decisions/)

```yaml
---
title: "ADR-NNN: Título da Decisão"
type: decision
status: proposed | accepted | deprecated | superseded
date: YYYY-MM-DD
deciders: ["[[Nome]]"]
tags: [decision, adr]
superseded_by: ""     # preencher se status=superseded
related_systems: ["[[Sistema]]"]
related_projects: ["[[Projeto]]"]
---
```

### Tópico (wiki/topics/)

```yaml
---
title: "Nome do Tópico"
type: topic
tags: [topic]
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_count: N
---
```

### Projeto (wiki/projects/)

```yaml
---
title: "Nome do Projeto"
type: project
status: active | completed | paused | cancelled
tags: [project]
team: ["[[Time]]"]
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_count: N
---
```

### Brief (raw/briefs/brief-NNN-titulo.md)

```yaml
---
title: "Brief: "
type: brief
status: draft | ready
tags: [brief]
related_projects: []   # ex: ["[[Projeto Alpha]]"]
created: YYYY-MM-DD
processed: false       # alterado para true após geração do PRD
---
```

### PRD (wiki/prds/prd-NNN-titulo.md)

```yaml
---
title: "PRD-NNN: Título"
type: prd
status: draft | approved | implemented
brief: "raw/briefs/brief-NNN-titulo.md"   # fonte de origem
tags: [prd]
related_projects: ["[[Projeto]]"]
related_concepts: ["[[Conceito]]"]
related_decisions: ["[[ADR-NNN: ]]"]
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

### Story (wiki/stories/story-NNN-titulo.md)

```yaml
---
title: "STORY-NNN: Título"
type: story
status: ready | in-progress | done | blocked
prd: "[[PRD-NNN: ]]"
priority: low | medium | high
estimate: S | M | L | XL
tags: [story]
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

### Daily (raw/daily/YYYY-MM-DD.md)

```yaml
---
title: "Daily — YYYY-MM-DD"
type: daily
date: YYYY-MM-DD
tags: [daily]
related_projects: []   # ex: ["[[Projeto Alpha]]"]
processed: false       # alterado para true após ingestão pelo LLM
---
```

### Log Entry

O `wiki/log.md` usa cabeçalhos `## [YYYY-MM-DD] operação | descrição` — não usa front matter YAML por ser append-only.

---

## Campos Obrigatórios (todos os tipos)

- `title` — string, título legível
- `type` — um dos tipos definidos acima
- `tags` — lista, sempre incluir o tipo como primeira tag
- `created` (exceto source) — data de criação da página
- `updated` (exceto source) — data da última atualização

## Campos Derivados Úteis

- `source_count` — Claude atualiza este campo a cada novo ingest que toca a página
- `aliases` — permite que `[[Alias]]` resolva para a página correta no Obsidian
