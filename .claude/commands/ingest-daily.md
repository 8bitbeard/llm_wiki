Re-ingira o daily de hoje de forma segura, mesmo que já tenha sido processado antes.

Este comando é projetado para ser executado múltiplas vezes no mesmo dia conforme o daily é atualizado.

Siga exatamente este processo:

1. Determine a data de hoje no formato YYYY-MM-DD
2. Leia o arquivo `raw/daily/YYYY-MM-DD.md` (substituindo pela data atual)
3. Se o arquivo não existir, informe o usuário e sugira criar com: `cp schema/templates/daily.md raw/daily/YYYY-MM-DD.md`
4. Leia o arquivo `wiki/topics/topic-atividades-YYYY-MM.md` se existir (página mensal do mês atual)
5. Atualize (ou crie) `wiki/topics/topic-atividades-YYYY-MM.md` integrando as atividades do dia:
   - Não substitua conteúdo de dias anteriores — apenas atualize a seção do dia de hoje
   - Use o template de `schema/templates/` se for criar a página mensal do zero
6. Identifique projetos, entidades ou conceitos mencionados no daily:
   - Atualize as páginas de projetos relevantes em `wiki/projects/` com registro de atividade
   - Crie links `[[]]` para entidades/conceitos mencionados
7. NÃO marque o arquivo raw com `processed: true` — daily notes em andamento permanecem abertas
8. Execute `python scripts/wiki_tool.py build-index` para atualizar o índice
9. Confirme ao usuário o que foi atualizado

Regra especial: este workflow é acumulativo e idempotente — executar múltiplas vezes no mesmo dia é seguro e apenas atualiza com o conteúdo mais recente.
