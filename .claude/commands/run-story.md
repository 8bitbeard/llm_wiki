Prepare um briefing consolidado e autocontido para execução de uma story por um agente Claude Code.

Argumento recebido (nome da story sem extensão, ex: story-003-implementar-login-callback): $ARGUMENTS

Siga exatamente este processo:

1. Leia o arquivo `wiki/stories/<argumento>.md` completamente
2. Leia o PRD de origem referenciado no campo `prd` da story
3. Leia **todas** as páginas wiki listadas na seção "Contexto do Wiki" da story — leia o conteúdo completo, não apenas os títulos
4. Marque a story como `status: in-progress` no front matter
5. Gere o **briefing consolidado** — um bloco único, autocontido, que o usuário colará como prompt de um novo agente Claude Code. O briefing deve incluir:

   **[CONTEXTO DO PRODUTO]**
   Resumo do que o produto faz e como esta story se encaixa, extraído do PRD e das páginas wiki de entidades/projetos lidos.

   **[O QUE FAZER]**
   Objetivo da story em linguagem clara + lista completa dos critérios de aceitação.

   **[CONTEXTO TÉCNICO]**
   Conteúdo relevante das páginas wiki lidas — não apenas links, mas o conhecimento em si: como os sistemas funcionam, quais padrões se aplicam, quais decisões foram tomadas e por quê. Este é o bloco mais importante: o agente de desenvolvimento não terá acesso ao wiki.

   **[RESTRIÇÕES]**
   Restrições técnicas e lista do que NÃO fazer, extraídos da story.

   **[DEFINIÇÃO DE PRONTO]**
   Checklist objetiva que o agente deve verificar antes de considerar a tarefa concluída.

6. Apresente o briefing ao usuário dentro de um bloco de código markdown para fácil cópia
7. Adicione ao final do briefing (fora do bloco): instrução para o agente atualizar o campo `status` da story para `done` após concluir, editando `wiki/stories/<argumento>.md`

Não implemente código. Não faça alterações além do campo `status: in-progress`. O objetivo deste comando é entregar um briefing completo — a execução acontece em uma sessão separada.
