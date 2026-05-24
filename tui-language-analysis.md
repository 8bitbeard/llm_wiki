# Análise: Melhor Linguagem para TUI do LLM-Wiki

## Context

Análise comparativa entre Rust, Go e Python para implementar um TUI extremamente responsivo e com design moderno para gerenciar os comandos do LLM-Wiki no Obsidian. O sistema LLM-Wiki usa 3 camadas (Raw → Wiki → Schema) com scripts Python (`wiki_tool.py`) para ingestão, linting, manutenção e query de notas.

### Operações que a TUI precisa cobrir
- Ingestão de novos arquivos brutos (`ingest`)
- Manutenção e linting do wiki (`maintain`, `lint`)
- Query do catálogo (`query`)
- Construção de índice/catálogo (`build-index`)
- Verificação de estrutura (`audit`)
- Execução do modelo local (Ollama)
- Visualização de logs e status em tempo real

---

## Análise das Linguagens

### Python + Textual

**Ecossistema TUI:**
- **Textual** — framework moderno CSS-driven; é o estado da arte em Python para TUI
- **Rich** — rendering bonito de tabelas, markdown, progress bars
- Integração direta com `wiki_tool.py` por importação (sem subprocess)

**Pontos fortes:**
- Integração nativa com os scripts Python existentes (import direto)
- Textual tem async nativo — comandos longos não travam a UI
- CSS-like styling: design moderno possível sem muito esforço
- Menor custo de desenvolvimento — ecossistema já em uso

**Pontos fracos:**
- Startup um pouco mais lento que Go/Rust
- GIL pode limitar paralelismo real (mas Textual usa asyncio, o que é suficiente para I/O)
- Distribuição mais complexa (precisa do Python no host ou empacotamento com PyInstaller)

---

### Go + Bubbletea (Charm ecosystem)

**Ecossistema TUI:**
- **Bubbletea** — arquitetura Elm (Model/Update/View), extremamente responsivo
- **Lip Gloss** — styling moderno (cores, bordas, layouts CSS-like)
- **Glamour** — rendering de markdown no terminal
- **Bubbles** — componentes reutilizáveis (spinners, tabelas, inputs, paginação)

**Pontos fortes:**
- Ecossistema Charm é visualmente o mais impressionante para TUIs modernas
- Goroutines tornam execução assíncrona de comandos natural e limpa
- Binário único distribuível (sem dependências)
- Startup instantâneo
- Performance e responsividade excelentes

**Pontos fracos:**
- Scripts Python serão chamados via `exec.Command` (subprocess), não importados
- Custo de aprendizado se o usuário não conhece Go
- Mais código boilerplate para o padrão Elm (Model/Msg/Cmd)

---

### Rust + Ratatui

**Ecossistema TUI:**
- **Ratatui** — sucessor do tui-rs; layout flexível, widgets ricos
- **Crossterm** — backend cross-platform para terminal handling
- **tokio** — async runtime para execução não-bloqueante

**Pontos fortes:**
- Performance máxima (zero-cost abstractions)
- Binário único estático
- Sem GIL nem garbage collector — responsividade determinística

**Pontos fracos:**
- Curva de aprendizado mais alta (borrow checker, lifetimes)
- Tempo de compilação mais lento
- Ecossistema TUI menos maduro visualmente que Charm/Bubbletea
- Ciclo de desenvolvimento mais lento — TUI iterativa é trabalhosa em Rust

---

## Recomendação

### Recomendação Principal: **Go + Bubbletea**

O ecossistema Charm (Bubbletea + Lip Gloss + Bubbles) é o melhor equilíbrio entre:
- **Design moderno** — styling com Lip Gloss produz TUIs visualmente impressionantes
- **Responsividade** — Goroutines para execução assíncrona dos scripts Python
- **Distribuição** — binário único, sem dependências
- **Maturidade** — Bubbletea é amplamente adotado (usado no GitHub CLI, etc.)

Os scripts Python (`wiki_tool.py`) seriam chamados como subprocessos, com streaming do output em tempo real para a TUI — o que é idiomático e funciona bem.

### Alternativa válida: **Python + Textual**

Se o objetivo for **menor tempo de desenvolvimento** e **integração mais próxima** com os scripts existentes, Textual é excelente. Permite importar `wiki_tool.py` diretamente, tem async nativo e CSS styling moderno. A única desvantagem real é ser ligeiramente menos "snappy" que Go.

### Rust: não recomendado para este caso

A complexidade de desenvolvimento de Rust não compensa para uma TUI de gerenciamento de comandos. O ganho de performance sobre Go é marginal para este tipo de aplicação.

---

## Arquitetura sugerida (Go + Bubbletea)

```
llm-wiki-tui/
├── main.go
├── model/        # Estado da aplicação (Bubbletea Model)
├── commands/     # Bubbletea Commands (async: exec.Command para wiki_tool.py)
├── ui/           # Views e Lip Gloss styles
└── config/       # Caminho do vault Obsidian
```

**Telas principais:**
1. **Dashboard** — status do vault (N raw sources, N wiki notes, último ingest)
2. **Commands** — lista de operações (ingest, maintain, lint, query) com preview
3. **Output** — log em tempo real do script executando
4. **Query** — input para buscar conceitos no catálogo

---

## Verificação

Após implementação:
1. Executar `go run .` e verificar responsividade do dashboard
2. Disparar `ingest` e confirmar que output do `wiki_tool.py` aparece em tempo real
3. Testar `lint` e `query` com vault existente
4. Verificar que UI não trava durante execução de comandos longos
