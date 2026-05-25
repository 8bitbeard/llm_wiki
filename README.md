# LLM Wiki — Base de Conhecimento de Trabalho

Wiki de conhecimento acumulativo mantida por Claude Code. Você deposita fontes brutas; o Claude estrutura, interliga e mantém tudo atualizado.

---

## Como Funciona

O sistema tem 3 camadas:

```
raw/     ← Você escreve aqui (fontes imutáveis)
wiki/    ← Claude escreve aqui (conhecimento estruturado)
schema/  ← Regras que governam o sistema
```

**Você** cuida de depositar documentos em `raw/` e fazer perguntas.  
**Claude** cuida de ler, extrair, interligar e manter o wiki atualizado.

---

## Pré-requisitos

- **Python 3.10+** — o script `wiki_tool.py` não tem dependências externas
- **Claude Code** — o agente que mantém o wiki (`npm install -g @anthropic-ai/claude-code`)
- **Git** — controle de versão do vault (já inicializado neste repositório)
- **Obsidian** *(opcional)* — para navegar o wiki visualmente com graph view e links

---

## Setup em um Novo Computador

```bash
# 1. Clone o repositório
git clone <url-do-repo> llm-wiki
cd llm-wiki

# 2. Verifique que Python 3.10+ está disponível
python3 --version

# 3. Teste o script
python3 scripts/wiki_tool.py stats

# 4. Abra no Claude Code
claude .
```

Se usar Obsidian: abra o diretório `llm-wiki/` como vault em `File → Open Folder as Vault`.

---

## Estrutura de Diretórios

```
llm-wiki/
├── CLAUDE.md                  # Constituição: regras e workflows do agente
├── raw/                       # Fontes brutas (nunca modificadas pelo Claude)
│   ├── docs/                  # Documentação técnica, specs, RFCs
│   ├── meetings/              # Transcrições e notas de reuniões
│   ├── articles/              # Artigos externos, papers, posts de blog
│   ├── projects/              # Briefings de projetos, planos de migração
│   ├── repos/                 # READMEs e contexto de repositórios
│   ├── standards/             # Padrões e convenções da empresa
│   ├── daily/                 # Entradas diárias de trabalho (YYYY-MM-DD.md)
│   └── briefs/                # Briefings de features para geração de PRDs
├── wiki/                      # Wiki mantida pelo Claude
│   ├── index.md               # Índice mestre (atualizado automaticamente)
│   ├── log.md                 # Histórico cronológico de operações
│   ├── entities/              # Pessoas, sistemas, times, tecnologias
│   ├── concepts/              # Padrões técnicos, conceitos, convenções
│   ├── decisions/             # Decisões arquiteturais (ADRs)
│   ├── topics/                # Sínteses e visões gerais por tema
│   ├── projects/              # Rastreamento de projetos
│   ├── prds/                  # PRDs gerados a partir de briefs
│   └── stories/               # Histórias atômicas prontas para agentes
├── schema/                    # Documentação de referência para o agente
│   ├── frontmatter.md         # Campos YAML obrigatórios por tipo de página
│   ├── naming.md              # Convenções de nomenclatura
│   ├── workflows.md           # Guias detalhados de cada operação
│   └── templates/             # Templates por tipo de página
└── scripts/
    └── wiki_tool.py           # Ferramenta CLI
```

---

## Slash Commands (Claude Code)

O projeto tem 9 comandos disponíveis diretamente no chat do Claude Code digitando `/`. Cada comando executa um workflow completo sem necessidade de descrever os passos manualmente.

### Gestão do Wiki

| Comando | Uso | Descrição |
|---------|-----|-----------|
| `/ingest` | `/ingest` | Ingere todos os arquivos em `raw/` com `processed: false`. Para cada fonte: cria páginas de sumário, entidades, conceitos e decisões no wiki, adiciona cross-references e atualiza o índice. |
| `/ingest-daily` | `/ingest-daily` | Re-ingere o daily de hoje com segurança. Atualiza a página mensal `wiki/topics/topic-atividades-YYYY-MM.md` sem sobrescrever dias anteriores. Seguro para executar múltiplas vezes no mesmo dia. |
| `/query` | `/query Como funciona o sistema de auth?` | Busca páginas relevantes no wiki, sintetiza uma resposta com citações `[[Página]]` e referências à fonte raw. Se a resposta gerar uma análise valiosa, pergunta se deve salvá-la como nova página em `wiki/topics/`. |
| `/wiki-lint` | `/wiki-lint` | Executa health-check completo do vault e corrige automaticamente: campos de frontmatter ausentes, links `[[]]` quebrados e páginas órfãs. Reporta fontes não processadas mas não as ingere. |

### Daily Standup

| Comando | Uso | Descrição |
|---------|-----|-----------|
| `/daily` | `/daily` | Executa `wiki_tool.py daily` para obter ontem/hoje/impedimentos e enriquece com contexto das páginas de projetos do wiki. Retorna o sumário no formato de standup. |

### Pipeline PRD → Stories → Agentes

Fluxo para transformar uma ideia de feature em histórias prontas para execução por agentes Claude Code:

| Comando | Uso | Descrição |
|---------|-----|-----------|
| `/new-brief` | `/new-brief autenticacao-oauth` | Cria um arquivo de brief em branco em `raw/briefs/brief-NNN-autenticacao-oauth.md` a partir do template. Informa ao usuário quais seções preencher antes de continuar. |
| `/create-prd` | `/create-prd brief-001-autenticacao-oauth` | Lê o brief preenchido pelo usuário, busca contexto no wiki (entidades, decisões, conceitos relacionados) e gera um PRD completo em `wiki/prds/`. A seção "Conexões com o Wiki" mapeia como a feature se relaciona com o estado atual do produto. |
| `/break-stories` | `/break-stories prd-001-autenticacao-oauth` | Lê o PRD e o contexto wiki referenciado, e decompõe em histórias atômicas salvas em `wiki/stories/`. Cada story tem: objetivo, contexto wiki específico, critérios de aceitação, restrições e o que não fazer. |
| `/run-story` | `/run-story story-003-implementar-login-callback` | Lê a story e todas as páginas wiki referenciadas, e gera um **briefing consolidado autocontido** — um bloco de texto pronto para colar como prompt em um novo agente Claude Code. O agente de desenvolvimento não precisa ter acesso ao wiki para executar. |

**Exemplo de uso do pipeline completo:**

```
1. /new-brief sistema-de-notificacoes
   → Cria raw/briefs/brief-001-sistema-de-notificacoes.md

2. (preencha o brief no editor)

3. /create-prd brief-001-sistema-de-notificacoes
   → Gera wiki/prds/prd-001-sistema-de-notificacoes.md

4. /break-stories prd-001-sistema-de-notificacoes
   → Gera wiki/stories/story-001-*.md, story-002-*.md, ...

5. /run-story story-001-configurar-fila-de-mensagens
   → Entrega o briefing para colar em um agente de desenvolvimento
```

---

## Operações Principais (linguagem natural)

Além dos slash commands, você pode descrever o que quer em linguagem natural:

| O que dizer | O que acontece |
|-------------|----------------|
| `"ingira as fontes pendentes"` | Claude processa todos os arquivos em `raw/` com `processed: false` |
| `"ingira raw/docs/meu-arquivo.md"` | Claude processa um arquivo específico |
| `"me dê meu status do dia"` | Claude executa `wiki_tool.py daily` + enriquece com wiki |
| `"faça a manutenção do wiki"` | Scan + build-index + lint + audit |
| `"faça um lint do wiki"` | Health-check e correção de issues |
| `"o que sabemos sobre X?"` | Claude busca no wiki e sintetiza |

---

## Daily Standup

### Criar a entrada do dia

```bash
cp schema/templates/daily.md raw/daily/$(date +%Y-%m-%d).md
```

Abra o arquivo e preencha:
- **O que fiz** — atividades concluídas desde ontem
- **O que farei hoje** — tarefas planejadas
- **Impedimentos** — bloqueios ou dependências pendentes

### Obter o status para standup

```bash
python3 scripts/wiki_tool.py daily
```

Ou no Claude Code: `/daily`

O CLI retorna o sumário imediatamente (sem LLM). O Claude enriquece com contexto dos projetos do wiki.

**Exemplo de output:**

```
=== Status para Daily Standup — 2026-05-26 ===

📅 ONTEM (2026-05-23)
  • Revisão do PR de autenticação
  • Reunião de alinhamento com o time de plataforma

📋 HOJE (2026-05-26)
  • Finalizar documentação do ADR-002
  • Code review dos PRs pendentes

⚠ IMPEDIMENTOS
  • Aguardando aprovação do ADR-001
```

O comando respeita fins de semana: se hoje for segunda-feira, "ontem" aponta para sexta.

---

## Referência de Comandos CLI

```bash
python3 scripts/wiki_tool.py scan               # Fontes raw não processadas
python3 scripts/wiki_tool.py build-index        # Reconstrói wiki/index.md
python3 scripts/wiki_tool.py search <query>     # Busca full-text no wiki
python3 scripts/wiki_tool.py lint               # Health-check (links, frontmatter, órfãos)
python3 scripts/wiki_tool.py audit              # Auditoria de estrutura completa
python3 scripts/wiki_tool.py audit --next-adr   # Próximo número ADR disponível
python3 scripts/wiki_tool.py audit --next-prd   # Próximo número PRD disponível
python3 scripts/wiki_tool.py audit --next-story # Próximo número STORY disponível
python3 scripts/wiki_tool.py stats              # Estatísticas do vault
python3 scripts/wiki_tool.py log                # Últimas 10 entradas do log
python3 scripts/wiki_tool.py log --last 30      # Últimas 30 entradas do log
python3 scripts/wiki_tool.py daily              # Sumário de standup
```

---

## O que Vai para Cada Pasta de `raw/`

| Pasta | Conteúdo |
|-------|----------|
| `raw/docs/` | Specs de API, RFCs, ADRs existentes, documentação de sistemas |
| `raw/meetings/` | Transcrições de reuniões, notas de sprint planning, atas |
| `raw/articles/` | Artigos técnicos externos, papers, posts de blog relevantes |
| `raw/projects/` | Briefings de projeto, planos de migração, OKRs, status reports |
| `raw/repos/` | READMEs de repositórios, ARCHITECTURE.md, changelogs relevantes |
| `raw/standards/` | Guias de estilo de código, convenções de branch/commit, runbooks |
| `raw/daily/` | Entradas diárias no formato `YYYY-MM-DD.md` |
| `raw/briefs/` | Briefings de features preenchidos pelo usuário para geração de PRDs |

---

## Git e Controle de Versão

O vault é um repositório git. Cada operação importante deve ser commitada:

```bash
# Após ingerir fontes
git add -A && git commit -m "ingest: nome-do-documento"

# Após daily standup
git add raw/daily/$(date +%Y-%m-%d).md && git commit -m "daily: $(date +%Y-%m-%d)"

# Após gerar PRD e stories
git add -A && git commit -m "feat: PRD-001 sistema de notificações + N stories"
```

O git é o sistema de backup. Se o Claude fizer algo errado, `git checkout` reverte.

---

## Obsidian (Opcional)

Para navegar o wiki visualmente:

1. Instale o [Obsidian](https://obsidian.md)
2. Abra o diretório `llm-wiki/` como vault
3. Use o **Graph View** para ver conexões entre páginas
4. Instale o plugin **Dataview** para queries sobre frontmatter
5. Instale o **Obsidian Web Clipper** no browser para clipar artigos direto para `raw/articles/`

---

## Documentação Interna

Para detalhes de implementação, leia os arquivos de schema:

- `CLAUDE.md` — regras, workflows e estrutura (lido pelo Claude em cada sessão)
- `schema/workflows.md` — guias detalhados de ingest, query, lint, daily standup
- `schema/frontmatter.md` — campos YAML obrigatórios por tipo de página (inclui brief, prd, story)
- `schema/naming.md` — convenções de nomenclatura de arquivos e títulos
- `wiki/index.md` — índice de todo o conhecimento acumulado
- `wiki/log.md` — histórico cronológico de todas as operações
