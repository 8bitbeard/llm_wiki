Quebre um PRD em histórias atômicas prontas para execução por agentes Claude Code.

Argumento recebido (nome do PRD sem extensão, ex: prd-001-autenticacao-oauth): $ARGUMENTS

Siga exatamente este processo:

1. Leia o arquivo `wiki/prds/<argumento>.md` completamente
2. Leia **todas** as páginas wiki listadas na seção "Conexões com o Wiki" do PRD — o contexto técnico completo é necessário para quebrar as stories corretamente
3. Analise os Requisitos Funcionais e decomponha em histórias atômicas seguindo este critério:
   - Cada story deve ser implementável em uma única sessão de agente
   - Cada story deve ter dependências internas resolvidas (não depender de outra story não concluída)
   - Stories de infraestrutura/setup devem vir antes de stories de funcionalidade
   - Prefira stories menores e mais focadas a stories grandes e abrangentes
4. Para cada story identificada:
   a. Execute `python scripts/wiki_tool.py audit --next-story` para obter o número sequencial
   b. Crie `wiki/stories/story-NNN-titulo.md` usando `schema/templates/story.md`, preenchendo:
      - "Contexto do Wiki": **apenas** as páginas do PRD relevantes para esta story específica (não todas), com descrição do porquê cada uma importa
      - "Critérios de Aceitação": checklist precisa e verificável, derivada dos requisitos do PRD
      - "Restrições Técnicas": extraídas das decisões e conceitos wiki pertinentes a esta story
      - "O que NÃO fazer": explícito, para evitar que o agente extrapole o escopo
5. Atualize a seção "Histórias Geradas" no PRD com links `[[STORY-NNN: Título]]` para cada story criada
6. Execute `python scripts/wiki_tool.py build-index`
7. Adicione entrada ao `wiki/log.md`: `## [YYYY-MM-DD] break-stories | N stories geradas para PRD-NNN: Título`
8. Apresente ao usuário um resumo das stories criadas com título, estimate e dependências

Regras:
- Nunca crie stories com dependências circulares
- Se uma story precisar de contexto de outra story não concluída, documente isso no campo "Restrições Técnicas"
- O campo "O que NÃO fazer" é obrigatório — nunca deixe em branco
