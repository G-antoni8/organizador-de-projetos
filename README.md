# Organizador de projetos para o Claude Code

Uma skill que limpa e organiza a memória de um projeto, para o Claude gastar menos tokens.
Serve para qualquer projeto: código, jogo, site, vídeo, estudo, textos.

**A ideia:** em vez de um `CLAUDE.md` gigante lido em toda mensagem, o projeto passa a ter um arquivo curto de regras, um mapa e uma nota por assunto. O Claude olha o mapa e abre só a nota de que precisa.

## Como usar

Abra o Claude Code na pasta do seu projeto e cole:

```text
Instale a skill deste repositório e rode ela no meu projeto: https://github.com/G-antoni8/organizador-de-projetos
```

Ele instala, organiza e avisa quando terminar. Nas próximas vezes, em qualquer projeto, basta:

```text
/organizar
```

## O que seu projeto ganha

```text
seu-projeto/
├── CLAUDE.md               regras curtas, lidas sempre
├── MAPA.md                 índice: qual nota abrir para cada assunto
└── docs/
    ├── proximos-passos.md  onde o trabalho parou e o que falta
    ├── <assunto>.md        uma nota por assunto, lida só quando precisa
    ├── historico/          registros antigos, que o Claude não lê
    └── backup/             cópia de tudo antes de mudar
```

## Comandos

Só o primeiro é necessário. Os outros também funcionam em português comum ("faz uma faxina", "por hoje é isso").

| Comando | O que faz |
|---|---|
| `/organizar` | Na primeira vez, monta tudo. Depois, faz a faxina. |
| `/organizar abrir <assunto>` | Retoma um assunto lendo só a nota dele |
| `/organizar fechar` | Anota onde parou antes de encerrar a conversa |
| `/organizar medir` | Mostra o que está pesando, sem mudar nada |

## Segurança

- Não altera o seu código, só as notas.
- Copia cada nota para `docs/backup/` antes de mudar.
- Não apaga nem muda arquivos de lugar sem mostrar a lista e receber o seu ok.

O Python é opcional: com ele a medição é automática, sem ele o Claude confere manualmente. O Obsidian também é opcional: abra a pasta do projeto como cofre para ver as notas em grafo.

## Instruções para o Claude que recebeu este link

1. Clone este repositório numa pasta temporária, fora do projeto do usuário.
2. Copie a pasta `organizar/` para `~/.claude/skills/organizar/` (no Windows, `%USERPROFILE%\.claude\skills\organizar\`). Se já existir uma skill com esse nome que não veio daqui, pergunte antes de substituir.
3. Se o usuário pediu para rodar no projeto, leia `~/.claude/skills/organizar/SKILL.md` e siga na pasta aberta. Não precisa reiniciar.
4. Avise que o comando é `/organizar` e que, se ele não aparecer, basta usar `/reload-skills` ou abrir uma conversa nova.
