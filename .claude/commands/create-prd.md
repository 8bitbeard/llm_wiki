Gere um PRD completo a partir de um brief, enriquecido com contexto do wiki.

Argumento recebido (nome do brief sem extensão, ex: brief-001-autenticacao-oauth): $ARGUMENTS

Siga exatamente este processo:

1. Leia o arquivo `raw/briefs/<argumento>.md` completamente
2. Valide que as seções obrigatórias estão preenchidas (não apenas com "-" ou vazias):
   - "O que precisa ser feito"
   - "Motivação de negócio"
   - "Critérios de sucesso"
   Se alguma estiver incompleta, liste o que falta e encerre sem gerar o PRD
3. Extraia termos-chave do brief (sistemas, conceitos, nomes próprios, tecnologias) e execute:
   `python scripts/wiki_tool.py search "<termos-chave>"`
4. Leia `wiki/index.md` para identificar páginas de entidades, decisões, conceitos e projetos relacionados ao brief
5. Leia as páginas wiki identificadas como relevantes — o objetivo é entender como esta feature se conecta com o estado atual do produto/sistemas documentados
6. Execute `python scripts/wiki_tool.py audit --next-prd` para obter o número sequencial
7. Crie `wiki/prds/prd-NNN-titulo.md` usando `schema/templates/prd.md`, preenchendo:
   - Seção "Conexões com o Wiki": links `[[]]` para todas as entidades, decisões e conceitos encontrados, com nota de relevância para cada um
   - Requisitos Funcionais: derivados do brief, enriquecidos com restrições das decisões wiki
   - Requisitos Não-Funcionais: baseados nos padrões e conceitos encontrados no wiki
   - Seção "Problema": reescrita do brief com contexto adicional do wiki
8. Marque `raw/briefs/<argumento>.md` com `processed: true` no front matter
9. Execute `python scripts/wiki_tool.py build-index`
10. Adicione entrada ao `wiki/log.md`: `## [YYYY-MM-DD] prd | PRD-NNN: Título`
11. Informe ao usuário o caminho do PRD gerado e o próximo passo: `/break-stories <nome-do-prd-sem-extensão>`

Regras:
- Não invente conexões com o wiki que não estejam evidenciadas nas fontes — cite apenas o que foi encontrado
- Se o wiki não tiver contexto relevante, diga isso explicitamente na seção "Conexões com o Wiki"
- Nunca sobrescreva um PRD existente — verifique antes se o arquivo já existe
