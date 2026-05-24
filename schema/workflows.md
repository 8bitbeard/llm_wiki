# Guias de Workflow Detalhados

---

## Workflow de Ingestão

### Quando ingerir

- Usuário adiciona arquivo em `raw/` e pede para processar
- Usuário diz "ingira", "processe", "adicione ao wiki"
- `python scripts/wiki_tool.py scan` retorna fontes não processadas

### Processo detalhado

**Passo 1 — Scan**
```bash
python scripts/wiki_tool.py scan
```
Liste as fontes pendentes. Se nenhuma, informe o usuário.

**Passo 2 — Leitura e análise**
- Leia o arquivo raw completamente
- Identifique: tipo do documento, data, autores/sistemas mencionados
- Liste mentalmente: entidades, conceitos, decisões, projetos tocados
- Para reuniões: capture decisões, action items, participantes

**Passo 3 — Página de sumário**
Use `schema/templates/source.md`. Salve em `wiki/` na categoria apropriada:
- Docs técnicos → `wiki/topics/` ou `wiki/decisions/`
- Reuniões → `wiki/topics/topic-reunioes.md` ou página dedicada se relevante
- Artigos → `wiki/topics/`
- Repositórios → `wiki/entities/system-<nome>.md` (atualizar/criar)

**Passo 4 — Entidades**
Para cada entidade identificada (pessoa, sistema, time, tecnologia):
1. Verifique se a página já existe em `wiki/entities/`
2. Se sim: leia o conteúdo atual e integre as novas informações
3. Se não: crie usando `schema/templates/entity.md`
4. Adicione cross-reference `[[Fonte]]` na seção "Mencionado em"

**Passo 5 — Conceitos**
Para cada conceito técnico relevante:
1. Verifique se existe em `wiki/concepts/`
2. Se sim: enriqueça com contexto novo (como a empresa usa o conceito)
3. Se não: crie usando `schema/templates/concept.md`

**Passo 6 — Decisões**
Se a fonte descrever decisões arquiteturais ou técnicas significativas:
1. Consulte próximo número ADR: `python scripts/wiki_tool.py audit --next-adr`
2. Crie `wiki/decisions/adr-NNN-titulo.md` usando `schema/templates/decision.md`
3. Inclua: contexto, problema, alternativas consideradas, decisão, consequências

**Passo 7 — Projetos**
Para cada projeto mencionado:
1. Verifique/atualize em `wiki/projects/`
2. Adicione referência à nova fonte na seção "Fontes"

**Passo 8 — Cross-references**
Revise todas as páginas criadas/atualizadas e garanta que estão interligadas com `[[links]]`. Uma boa página de entidade aponta para projetos, conceitos, decisões relacionados. Uma boa página de conceito aponta para sistemas que o usam.

**Passo 9 — Index e Log**
```bash
python scripts/wiki_tool.py build-index
```
Adicione ao `wiki/log.md`:
```
## [YYYY-MM-DD] ingest | <Título ou descrição da fonte>

- Arquivo: `raw/categoria/arquivo.md`
- Páginas criadas: [[X]], [[Y]]
- Páginas atualizadas: [[A]], [[B]]
- Decisões: [[ADR-NNN]]
```

---

## Workflow de Query

### Tipos de query

**Pergunta factual**: "Qual banco de dados usa o sistema X?"
- Leia index, busque páginas relevantes, responda com citações

**Análise/Comparação**: "Compare as abordagens de autenticação dos sistemas A e B"
- Sintetize de múltiplas páginas, produza resposta estruturada
- **Salve como nova página** em `wiki/topics/` se a análise for valiosa

**Exploração**: "O que sabemos sobre o projeto Y?"
- Compile tudo do wiki sobre o projeto, inclua links para decisões, entidades, fontes

### Regra de ouro
> Se a resposta exigiu síntese não-trivial, ela é conhecimento novo. Salve-a no wiki.

---

## Workflow de Lint

### Quando executar
- Pedido explícito do usuário ("faça uma revisão", "lint", "manutenção")
- Após grandes ingestões (>5 fontes de uma vez)
- Periodicamente (semanal/quinzenal)

### Checklist

```bash
python scripts/wiki_tool.py lint
```

O script reporta automaticamente:
- [ ] Páginas sem front matter válido
- [ ] Links `[[...]]` que não resolvem para nenhuma página
- [ ] Páginas órfãs (sem inbound links de outras páginas wiki)
- [ ] Fontes raw com `processed: false` ou sem campo `processed`
- [ ] Páginas com `source_count: 0` mas com conteúdo (indica falta de citação)

Verifique manualmente:
- [ ] Contradições entre páginas (ex: dois ADRs dizendo coisas opostas sobre o mesmo sistema)
- [ ] Conceitos mencionados em muitas páginas mas sem página própria
- [ ] Entidades que cresceram o suficiente para merecer subdivisão

### Após lint
Adicione entrada ao log:
```
## [YYYY-MM-DD] lint | <N> issues encontrados, <M> resolvidos
```

---

## Workflow de Manutenção Completa

Execute quando o usuário pedir "mantenha o wiki", "faça a manutenção completa":

1. `python scripts/wiki_tool.py scan` → ingerir pendentes se houver
2. `python scripts/wiki_tool.py build-index` → atualizar índice
3. `python scripts/wiki_tool.py lint` → health-check
4. `python scripts/wiki_tool.py audit` → auditoria de estrutura
5. `python scripts/wiki_tool.py stats` → relatório de crescimento
6. Resumir ao usuário: N páginas, N fontes, issues encontrados/resolvidos

---

## Convenções de Síntese

Ao escrever páginas wiki, siga estas diretrizes:

**Integração, não duplicação**: Se uma entidade já tem página, leia-a antes de escrever. Integre o novo conhecimento — não substitua, não duplique.

**Contexto da empresa primeiro**: Para conceitos técnicos, descreva como a empresa usa o conceito, não a definição genérica da Wikipedia. A definição genérica pode ser um parágrafo curto; o contexto específico é o valor.

**Decisões têm porquê**: Páginas de decisão sem "por quê escolhemos isso" e "o que consideramos" são de pouco valor. Capture o raciocínio.

**Contradições visíveis**: Se nova fonte contradiz informação existente, não sobrescreva silenciosamente. Adicione uma seção `## Nota sobre contradição` e cite ambas as fontes. Peça ao usuário para resolver se necessário.
