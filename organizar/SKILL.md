---
name: organizar
description: Organiza e limpa a memória de qualquer projeto para gastar menos tokens - CLAUDE.md curto, MAPA.md e uma nota por assunto em docs/. Use em /organizar, ou quando a pessoa pedir para organizar o projeto, fazer faxina nas notas, reduzir gasto de tokens ou encurtar o CLAUDE.md, e para abrir ou fechar um assunto num projeto já organizado por esta skill.
argument-hint: "[abrir <assunto> | fechar | faxina | medir]"
---
# Organizar

Pedido: $ARGUMENTS

Trabalhe na pasta aberta. A pasta da skill é `${CLAUDE_SKILL_DIR}` (se isso não virou um caminho, é a pasta deste arquivo). Leia nela **só** o guia do caso:

| Caso | Guia |
|---|---|
| Sem argumento, e falta `MAPA.md` ou `docs/proximos-passos.md` | `guias/primeira-vez.md` |
| Sem argumento, e os dois existem; ou "faxina" | `guias/faxina.md` |
| `abrir <assunto>` ou retomar algo | `guias/abrir.md` |
| `fechar`, "por hoje é isso", "vou parar" | `guias/fechar.md` |
| `medir`, "o que está pesando?" | `guias/medir.md` |

## Regras de todos os casos

- **Só notas.** Não altere código, configurações nem arquivos de trabalho da pessoa.
- **Backup antes.** Copie cada nota existente para `docs/backup/<AAAA-MM-DD>/`, mantendo o caminho e somando `.bak` ao nome (`docs/x.md` vira `docs/backup/<data>/docs/x.md.bak`). Não sobrescreva um backup: se ele já existir, use `<data>-2`.
- **Apagar ou mover só com ok.** Junte tudo numa lista única, com o motivo de cada item, e espere a resposta. Apagados vão para a lixeira do sistema; se não der, para `docs/backup/`.
- **Nada se perde.** Ao dividir ou encurtar, toda regra, decisão e pendência precisa existir no destino antes de sair da origem.
- **Não invente.** Se duas notas se contradizem, vale a mais recente; se não der para saber, pergunte.
- **Sem segredos.** Não copie senhas, chaves nem tokens para as notas. Se encontrar algum, avise sem repetir o valor.
- Responda no idioma da pessoa, curto e em palavras simples.
