Execute o workflow completo de ingestão de fontes raw pendentes.

Siga exatamente este processo:

1. Execute `python scripts/wiki_tool.py scan` para listar fontes não processadas
2. Se não houver fontes pendentes, informe o usuário e encerre
3. Para cada fonte não processada, execute o workflow de ingestão completo:
   a. Leia o arquivo raw completamente
   b. Resuma brevemente os pontos-chave identificados
   c. Crie a página de sumário em `wiki/` usando o template apropriado de `schema/templates/`
   d. Identifique e atualize/crie páginas de entidades mencionadas em `wiki/entities/`
   e. Identifique e atualize/crie páginas de conceitos técnicos em `wiki/concepts/`
   f. Identifique decisões arquiteturais — crie páginas em `wiki/decisions/` se houver ADRs
   g. Atualize páginas de projetos relevantes em `wiki/projects/`
   h. Adicione cross-references `[[links]]` entre todas as páginas tocadas
   i. Adicione `processed: true` no front matter do arquivo raw (se for daily note, só marque como processed se o dia já tiver encerrado)
4. Execute `python scripts/wiki_tool.py build-index` para atualizar o índice
5. Adicione uma entrada ao `wiki/log.md` por fonte ingerida:
   `## [YYYY-MM-DD] ingest | <Título da Fonte>`

Regras obrigatórias:
- NUNCA modifique o conteúdo de arquivos em `raw/` além do campo `processed:` no front matter
- Nunca sobrescreva páginas wiki existentes — leia o conteúdo atual e integre
- Todo arquivo wiki deve ter front matter YAML válido conforme `schema/frontmatter.md`
- Use links Obsidian `[[nome-da-página]]` — nunca links markdown `[texto](caminho)` entre páginas wiki
- Toda afirmação numa página wiki deve ter referência à fonte raw de origem
