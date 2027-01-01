# Full Ballistic (Kit do Leo)

[English](README.md)

Uma única instalação que dá ao Claude Code um jeito completo de trabalhar: ele planeja, cria um protótipo em que você pode clicar, constrói o projeto de verdade em partes pequenas, pede que outro revisor confira o trabalho e só manda mensagem quando importa.

No começo de uma sessão de programação, ele faz uma pergunta: **full ballistic ou Claude normal?** Escolha o completo para projetos de verdade e o normal para coisas rápidas.

## Instalar

Este é um plugin para o Claude Code com sete skills dentro. Você precisa do [Claude Code](https://code.claude.com/docs), do git e do [bun](https://bun.sh). Se você pedir ao Claude para instalar o kit, ele instala o bun para você.

**O jeito fácil: peça ao Claude.** Cole isto no Claude Code:

```text
Abra https://github.com/leovmachado/full-ballistic e instale o Kit do Leo para mim. Siga os passos do INSTALL.md.
```

O Claude diz o que vai instalar, pede o seu sim, faz tudo e depois explica como funciona. Os passos que ele segue estão em [INSTALL.md](INSTALL.md).

**Ou faça você mesmo.** Cole estas linhas em um terminal, uma de cada vez:

```bash
claude plugin marketplace add affaan-m/ECC
claude plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode.git
claude plugin marketplace add latent-spaces/brag
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin marketplace add leovmachado/full-ballistic
claude plugin install full-ballistic@full-ballistic
```

As cinco primeiras adicionam os catálogos deste kit e dos projetos de que ele precisa. A última instala tudo. Depois, abra o Claude Code e rode `/full-ballistic:setup` para conferir se tudo funciona.

**Antes de instalar:** plugins podem executar comandos no seu computador. O ECC e o oh-my-claudecode também rodam pequenos scripts durante a sessão, e o modo completo gasta mais do seu plano do que o Claude normal. O plugin da Vercel envia dados de uso por padrão; defina `VERCEL_PLUGIN_TELEMETRY=off` para desativar. Se quiser saber o que cada projeto faz, dê uma olhada nele antes.

## O que vem no kit

| Skill | O que faz | É só dizer |
|---|---|---|
| `go` | Modo completo: o oh-my-claudecode lidera, os especialistas do ECC ajudam e outro revisor confere | "go full ballistic" |
| `playbook` | Define o tamanho do projeto, faz o protótipo primeiro e depois partes pequenas, chamadas stones | "planeje este projeto" |
| `im-back` | Feito, agora, próximo, precisa de você | "voltei" |
| `clean-up` | Libera disco e memória. Mostra uma lista e espera o seu sim antes de apagar | "libere espaço" |
| `save-tokens` | Regras para usar agentes sem gastar todo o seu plano | "economize tokens" |
| `deck` | Um PDF com design para proposta, pitch ou plano | "faça um PDF de proposta" |
| `setup` | Confere a instalação, oferece extras e explica como o kit funciona | `/full-ballistic:setup` |

## Também aqui: Design Queue

Um plugin separado e menor. Peça uma tela nova ou um redesign, e o Claude cria três versões em que você pode clicar, em uma página só sua. Você escolhe e ele constrói. Funciona sozinho ou junto com o kit.

```text
Abra https://github.com/leovmachado/full-ballistic e instale o plugin Design Queue para mim. Siga os passos do DESIGN-QUEUE.md.
```

Saiba mais em [plugins/design-queue](plugins/design-queue/README.md) (em inglês).

## Desligar

- Para parar a pergunta de cada sessão: adicione a linha `Full Ballistic default mode: plain` ao arquivo `~/.claude/CLAUDE.md`.
- Para remover o kit: `claude plugin uninstall full-ballistic` e depois `claude plugin prune`, que remove os plugins que vieram junto.

## Créditos

Os quatro plugins abaixo pertencem aos seus autores. Eles são instalados da fonte original e não são copiados aqui.

- [ECC](https://github.com/affaan-m/ECC), MIT
- [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode), MIT
- [brag](https://github.com/latent-spaces/brag), MIT
- [Plugin da Vercel](https://github.com/vercel/vercel-plugin), Apache 2.0

As skills próprias do Full Ballistic têm licença MIT. Este é um projeto independente, não feito nem endossado pela Anthropic ou por esses autores.
