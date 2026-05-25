# Convenções de Nomenclatura

---

## Nomes de Arquivo

Use **kebab-case** sempre. Nomes em inglês ou português — seja consistente dentro de uma categoria.

| Tipo | Padrão | Exemplo |
|------|--------|---------|
| Entidade (pessoa) | `person-nome-sobrenome.md` | `person-joao-silva.md` |
| Entidade (sistema) | `system-nome-do-sistema.md` | `system-api-pagamentos.md` |
| Entidade (time) | `team-nome-do-time.md` | `team-plataforma.md` |
| Entidade (tecnologia) | `tech-nome.md` | `tech-postgresql.md` |
| Conceito (padrão) | `pattern-nome.md` | `pattern-event-sourcing.md` |
| Conceito (padrão empresa) | `standard-nome.md` | `standard-branch-naming.md` |
| Conceito (conceito técnico) | `concept-nome.md` | `concept-circuit-breaker.md` |
| Decisão | `adr-NNN-titulo-curto.md` | `adr-001-escolha-do-banco.md` |
| Tópico | `topic-nome.md` | `topic-arquitetura-de-dados.md` |
| Projeto | `project-nome.md` | `project-migracao-auth.md` |

**ADRs**: numerados sequencialmente a partir de `001`. Consulte `wiki/decisions/` para o próximo número disponível.

---

## Títulos de Página (campo `title` no front matter)

- Entidades: nome próprio/oficial exato. Ex: `"API de Pagamentos"`, `"João Silva"`
- Conceitos: nome técnico em uso na empresa. Ex: `"Event Sourcing"`, `"Padrão de Branch"`
- Decisões: `"ADR-NNN: Descrição Concisa"`. Ex: `"ADR-001: Migração do banco para PostgreSQL"`
- Tópicos: substantivo plural ou frase nominal. Ex: `"Arquitetura de Dados"`, `"Padrões de Desenvolvimento"`
- Projetos: nome oficial do projeto. Ex: `"Migração do Auth"`

---

## Links Internos `[[...]]`

- Use o `title` da página como texto do link quando possível: `[[API de Pagamentos]]`
- Se o título for longo, use alias: `[[ADR-001: Migração do banco para PostgreSQL|ADR-001]]`
- Nunca use caminhos de arquivo em links internos — use sempre o título ou alias

---

## Tags

Tags devem ser lowercase, sem espaços, use hífens se necessário.

Tags reservadas do sistema: `source`, `entity`, `concept`, `decision`, `topic`, `project`, `daily`, `brief`, `prd`, `story`
Tags de domínio livres: `backend`, `frontend`, `infra`, `dados`, `segurança`, etc.

---

## Arquivos Raw

Não há convenção de nomenclatura obrigatória para `raw/` — preserve o nome original do documento quando possível. Se renomear, use kebab-case descritivo.

Sugestões de prefixo:
- `raw/meetings/YYYY-MM-DD-assunto.md`
- `raw/docs/nome-do-sistema-especificacao.md`
- `raw/articles/titulo-do-artigo.md`

## Briefs (`raw/briefs/`)

Convenção **obrigatória**: `brief-NNN-titulo-kebab.md` — numeração sequencial a partir de `001`.

Exemplos:
- `raw/briefs/brief-001-autenticacao-oauth.md`
- `raw/briefs/brief-002-notificacoes-push.md`

## PRDs (`wiki/prds/`)

Convenção **obrigatória**: `prd-NNN-titulo-kebab.md` — o número deve espelhar o brief de origem quando possível.

Títulos no front matter: `"PRD-NNN: Descrição Concisa"`. Ex: `"PRD-001: Autenticação OAuth"`

## Stories (`wiki/stories/`)

Convenção **obrigatória**: `story-NNN-titulo-kebab.md` — numeração global sequencial, independente do PRD.

Títulos no front matter: `"STORY-NNN: Descrição Concisa"`. Ex: `"STORY-003: Implementar callback de login"`

## Entradas Daily (`raw/daily/`)

Convenção **obrigatória**: `YYYY-MM-DD.md` — sem prefixo, pois a pasta já define o tipo.

Exemplos:
- `raw/daily/2026-05-26.md`
- `raw/daily/2026-05-27.md`

Uma entrada por dia de trabalho. Não crie entradas para finais de semana ou feriados — o comando `daily` já ignora esses dias automaticamente ao determinar "ontem".
