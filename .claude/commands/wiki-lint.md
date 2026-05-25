Execute o health-check completo do wiki e corrija os problemas encontrados.

Siga exatamente este processo:

1. Execute `python scripts/wiki_tool.py lint` e analise o relatório completo
2. Se não houver issues, informe o usuário e encerre
3. Para cada categoria de issue encontrada, corrija na seguinte ordem de prioridade:

   **[frontmatter]** — campos obrigatórios ausentes:
   - Leia a página com problema
   - Adicione os campos faltantes (`title`, `type`, `tags`) seguindo `schema/frontmatter.md`

   **[broken-link]** — links `[[]]` que não resolvem:
   - Verifique se a página referenciada existe com nome diferente (renomeada/typo)
   - Se existir com outro nome: corrija o link
   - Se não existir: avalie se deve criar a página ou remover o link

   **[orphan]** — páginas sem nenhum inbound link:
   - Identifique páginas do wiki que deveriam referenciar a página órfã
   - Adicione os links `[[]]` apropriados nessas páginas

   **[unprocessed]** — fontes raw não processadas:
   - Liste para o usuário, mas NÃO ingira automaticamente — apenas informe
   - Exceção: se o usuário já pediu para ingerir junto com o lint, execute o workflow de ingestão

4. Execute `python scripts/wiki_tool.py build-index` após as correções
5. Execute `python scripts/wiki_tool.py lint` novamente para confirmar que os issues foram resolvidos
6. Adicione entrada ao `wiki/log.md`:
   `## [YYYY-MM-DD] lint | <N> issues resolvidos`

Nunca corrija issues de `[unprocessed]` automaticamente — esses requerem ingestão completa via `/ingest`.
