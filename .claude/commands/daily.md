Gere o sumário de standup para a daily meeting de hoje.

Siga exatamente este processo:

1. Execute `python scripts/wiki_tool.py daily` para obter o sumário base (ontem + hoje + impedimentos)
2. Leia `wiki/index.md` para identificar páginas de projetos mencionados nas atividades
3. Para cada projeto mencionado, leia a página correspondente em `wiki/projects/` e enriqueça com contexto relevante (status atual, próximos passos, dependências)
4. Apresente o resultado no formato de standup:

---
**ONTEM** — o que foi feito  
**HOJE** — o que será feito  
**IMPEDIMENTOS** — bloqueios (se houver)

---

5. Se identificar que o daily de hoje (`raw/daily/YYYY-MM-DD.md`) não foi criado ainda, avise o usuário

Não adicione entrada ao log para este comando — é uma consulta de leitura, não uma modificação do wiki.
