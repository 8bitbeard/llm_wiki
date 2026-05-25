Crie um novo arquivo de brief em branco para o usuário preencher.

Argumento recebido (nome do brief em kebab-case): $ARGUMENTS

Siga exatamente este processo:

1. Liste os arquivos existentes em `raw/briefs/` para determinar o próximo número sequencial (brief-001, brief-002, etc.)
2. Construa o nome do arquivo: `raw/briefs/brief-NNN-<argumento>.md` onde NNN é o próximo número com zero-padding (001, 002...)
3. Copie o conteúdo de `schema/templates/brief.md` para o novo arquivo, preenchendo apenas:
   - `title`: `"Brief: <argumento em título case>"`
   - `created`: data de hoje no formato YYYY-MM-DD
4. Informe ao usuário:
   - O caminho completo do arquivo criado
   - Quais seções precisam ser preenchidas antes de executar `/create-prd`
   - O comando exato para acionar o próximo passo: `/create-prd <nome-do-arquivo-sem-extensão>`

Não preencha nenhuma seção de conteúdo — o brief é responsabilidade do usuário.
