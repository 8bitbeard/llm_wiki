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
│   ├── projects/              # Briefings de projetos, PRDs
│   ├── repos/                 # READMEs e contexto de repositórios
│   ├── standards/             # Padrões e convenções da empresa
│   └── daily/                 # Entradas diárias de trabalho (YYYY-MM-DD.md)
├── wiki/                      # Wiki mantida pelo Claude
│   ├── index.md               # Índice mestre (atualizado automaticamente)
│   ├── log.md                 # Histórico cronológico de operações
│   ├── entities/              # Pessoas, sistemas, times, tecnologias
│   ├── concepts/              # Padrões técnicos, conceitos, convenções
│   ├── decisions/             # Decisões arquiteturais (ADRs)
│   ├── topics/                # Sínteses e visões gerais por tema
│   └── projects/              # Rastreamento de projetos
├── schema/                    # Documentação de referência para o agente
│   ├── frontmatter.md         # Campos YAML obrigatórios por tipo de página
│   ├── naming.md              # Convenções de nomenclatura
│   ├── workflows.md           # Guias detalhados de cada operação
│   └── templates/             # Templates por tipo de página
└── scripts/
    └── wiki_tool.py           # Ferramenta CLI
```

---

## Operações Principais

### Adicionar uma fonte e ingerir

```bash
# 1. Copie o documento para a pasta correta
cp minha-spec.md raw/docs/

# 2. Peça ao Claude para ingerir
# No Claude Code, escreva:
"ingira as fontes pendentes"
```

O Claude vai ler o documento, extrair entidades/conceitos/decisões, criar e interligar páginas wiki, e atualizar o índice.

### Fazer uma pergunta

Escreva diretamente no Claude Code:

```
"o que sabemos sobre o sistema de autenticação?"
"compare as abordagens de logging dos projetos X e Y"
"quais decisões de arquitetura foram tomadas em maio?"
```

O Claude busca no wiki, sintetiza a resposta com citações, e salva análises valiosas como novas páginas.

### Verificar fontes pendentes

```bash
python3 scripts/wiki_tool.py scan
```

### Fazer manutenção do wiki

```bash
# No Claude Code:
"faça a manutenção do wiki"

# Ou via CLI (diagnóstico sem LLM):
python3 scripts/wiki_tool.py lint
python3 scripts/wiki_tool.py audit
```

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

Ou escreva no Claude Code:

```
"me dê meu status do dia"
```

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
python3 scripts/wiki_tool.py scan              # Fontes raw não processadas
python3 scripts/wiki_tool.py build-index       # Reconstrói wiki/index.md
python3 scripts/wiki_tool.py search <query>    # Busca full-text no wiki
python3 scripts/wiki_tool.py lint              # Health-check (links, frontmatter, órfãos)
python3 scripts/wiki_tool.py audit             # Auditoria de estrutura completa
python3 scripts/wiki_tool.py audit --next-adr  # Próximo número ADR disponível
python3 scripts/wiki_tool.py stats             # Estatísticas do vault
python3 scripts/wiki_tool.py log               # Últimas 10 entradas do log
python3 scripts/wiki_tool.py log --last 30     # Últimas 30 entradas do log
python3 scripts/wiki_tool.py daily             # Sumário de standup
```

---

## Vocabulário do Claude Code

Frases que acionam os workflows principais:

| O que dizer | O que acontece |
|-------------|----------------|
| `"ingira as fontes pendentes"` | Claude processa todos os arquivos em `raw/` com `processed: false` |
| `"ingira raw/docs/meu-arquivo.md"` | Claude processa um arquivo específico |
| `"me dê meu status do dia"` | Claude executa `wiki_tool.py daily` + enriquece com wiki |
| `"faça a manutenção do wiki"` | Scan + build-index + lint + audit |
| `"faça um lint do wiki"` | Health-check e correção de issues |
| `"o que sabemos sobre X?"` | Claude busca no wiki e sintetiza |

---

## O que Vai para Cada Pasta de `raw/`

| Pasta | Conteúdo |
|-------|----------|
| `raw/docs/` | Specs de API, RFCs, ADRs existentes, documentação de sistemas |
| `raw/meetings/` | Transcrições de reuniões, notas de sprint planning, atas |
| `raw/articles/` | Artigos técnicos externos, papers, posts de blog relevantes |
| `raw/projects/` | PRDs, briefings de projeto, planos de migração, OKRs |
| `raw/repos/` | READMEs de repositórios, ARCHITECTURE.md, changelogs relevantes |
| `raw/standards/` | Guias de estilo de código, convenções de branch/commit, runbooks |
| `raw/daily/` | Entradas diárias no formato `YYYY-MM-DD.md` |

---

## Git e Controle de Versão

O vault é um repositório git. Cada operação importante deve ser commitada:

```bash
# Após ingerir fontes
git add -A && git commit -m "ingest: nome-do-documento"

# Após daily standup
git add raw/daily/$(date +%Y-%m-%d).md && git commit -m "daily: $(date +%Y-%m-%d)"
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
- `schema/frontmatter.md` — campos YAML obrigatórios por tipo de página
- `schema/naming.md` — convenções de nomenclatura de arquivos e títulos
- `wiki/index.md` — índice de todo o conhecimento acumulado
- `wiki/log.md` — histórico cronológico de todas as operações
