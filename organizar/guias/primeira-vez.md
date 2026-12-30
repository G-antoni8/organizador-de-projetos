# Primeira vez: montar a estrutura

O pedido da pessoa já autoriza criar a estrutura e reorganizar as notas com backup. Faça os passos 1 a 5 sem parar para perguntar.

## 1. Conhecer
- Rode a medição (`guias/medir.md`) e guarde o "antes".
- Liste as pastas principais. Leia `CLAUDE.md`, `README.md` e as notas soltas. Não leia o código inteiro: só o bastante para saber o que o projeto é.
- Se houver subprojetos independentes, cada um terá os próprios `CLAUDE.md` e `docs/`; na raiz ficam as regras comuns e um `MAPA.md` que aponta para todos.

## 2. Separar por assunto
- Escolha os assuntos pelo que a pessoa pediria ("mexer no login", "gravar o episódio"), não pelo tipo de arquivo.
- Crie uma nota só quando houver conteúdo para ela. Em projeto vazio, bastam os três arquivos do passo 3.
- Notas que já servem ficam onde estão e apenas entram no mapa. Documentação pública do projeto também.

## 3. Criar os arquivos
Use os modelos da pasta `modelos/`, trocando tudo que está entre `{{ }}`:
- `CLAUDE.md`: o que o projeto é e as regras que valem sempre. Se já existir, preserve as regras da pessoa e leve os detalhes para as notas.
- `MAPA.md`: uma linha por nota, dizendo **quando** abrir.
- `docs/proximos-passos.md`: estado atual e pendências.
- `docs/<assunto>.md`: uma por assunto.

Limites: `CLAUDE.md` até 3.500 tokens (quanto menor, melhor), `docs/proximos-passos.md` até 3.000, notas até 4.000. Um token vale cerca de 4 bytes.

## 4. Conferir
- Compare com o backup: cada regra, decisão e pendência antiga está em algum lugar?
- Rode a medição de novo. Corrija links quebrados e notas fora do mapa.

## 5. Contar o resultado
Em poucas linhas: tokens lidos em toda conversa, antes e depois; notas criadas; onde está o backup. Explique o uso: uma conversa por assunto, e `/organizar fechar` antes de sair.

## 6. Pedir ok para o resto
Só se houver o que propor, mostre uma lista única e espere:
- arquivos duplicados, abandonados ou fora de lugar. Antes de propor mover, procure o nome e o caminho do arquivo no projeto: se algo o usa, não proponha;
- arquivos enormes que o Claude não deve ler (vídeo, exportação): sugira `permissions.deny` em `.claude/settings.json`, por exemplo `"Read(/videos/**)"`;
- em repositório compartilhado, se `docs/backup/` deve entrar no `.gitignore`.
