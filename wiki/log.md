# Wiki Log

Log cronológico append-only. Cada entrada começa com `## [YYYY-MM-DD] operação | descrição`.

Para ver as últimas N entradas: `python scripts/wiki_tool.py log --last N`
Para filtrar por operação: `grep "^## \[" wiki/log.md | grep "ingest"`

---

## [2026-05-24] init | Wiki inicializado

- Estrutura de diretórios criada
- CLAUDE.md (schema/constituição) configurado
- Templates criados: source, entity, concept, decision, topic, project
- Scripts: wiki_tool.py disponível
- Aguardando primeira ingestão de fontes raw
