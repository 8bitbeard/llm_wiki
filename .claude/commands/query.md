Responda à seguinte pergunta consultando o wiki:

> $ARGUMENTS

Siga exatamente este processo:

1. Leia `wiki/index.md` para identificar páginas relevantes ao tema da pergunta
2. Execute `python scripts/wiki_tool.py search "<termos-chave da pergunta>"` para busca complementar
3. Leia todas as páginas wiki identificadas como relevantes
4. Sintetize uma resposta clara com citações no formato `[[Título da Página]]` e referências ao arquivo raw de origem (ex: `raw/docs/arquivo.md`) quando aplicável
5. Se a resposta revelar análise, comparação ou síntese que ainda não existe no wiki como página própria, pergunte ao usuário se deseja salvar em `wiki/topics/`
6. Se salvar uma nova página: siga as regras de front matter de `schema/frontmatter.md`, adicione cross-references, atualize `wiki/index.md` com `python scripts/wiki_tool.py build-index`, e adicione entrada ao `wiki/log.md`:
   `## [YYYY-MM-DD] query | <Pergunta resumida>`
