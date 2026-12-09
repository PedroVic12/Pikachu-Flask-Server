# Docker + Bash para monitorar seus projetos

## Objetivo
Aprender, na prática, a empacotar o **Kanban** e o **Gohan** em containers e monitorá-los com um script Bash.

## Contexto / Tecnologias
Docker, Docker Compose, Nginx, Bash (`curl`, `docker inspect`, `df`, `free`).

## Pré-requisito: instalar o Docker (Arch Linux)
O Docker **não está instalado** nesta máquina. Depois de instalar, estes arquivos ainda não foram testados com `docker build`.
```bash
sudo pacman -S docker docker-compose
sudo systemctl enable --now docker
sudo usermod -aG docker $USER   # sair e entrar na sessão de novo
docker run --rm hello-world     # teste
```
Atenção: o disco `/` está em ~96% de uso. Imagens Docker ocupam espaço; limpe com `docker system prune` e confira com `docker system df`.

## Arquivos (pasta `deploy/monitoramento/`)
| Arquivo | Função |
|---|---|
| `kanban.Dockerfile` | Imagem do Kanban (Next.js em modo dev, pois `next.config.js` usa `output:'export'` e as rotas `/api/excel/*` precisam de servidor) |
| `gohan.Dockerfile` | Build do Vite em um estágio e Nginx servindo o `dist` no outro (multi-stage) |
| `docker-compose.yml` | Sobe os dois: Kanban em `localhost:3001`, Gohan em `localhost:8080` |
| `monitorar.sh` | Verifica HTTP, estado do container, disco e memória; reinicia o que cair |

Os caminhos da planilha/notas do Kanban vêm das variáveis `KANBAN_XLSX_PATH` e `KANBAN_NOTES_DIR` (no compose apontam para volumes do seu disco, então a `kanban.xlsx` real continua sendo a mesma).

## Passo a passo
```bash
cd Pikachu-Flask-Server/deploy/monitoramento
docker compose build          # constrói as imagens
docker compose up -d          # sobe em segundo plano
docker compose ps             # lista containers e saúde
./monitorar.sh status         # painel rápido
./monitorar.sh logs kanban    # logs
./monitorar.sh watch 30       # monitora a cada 30s, reinicia se cair
docker compose down           # derruba tudo
```

## Conceitos para estudar (com mini-exercícios)
1. **Imagem vs container:** imagem é a receita; container é ela rodando. Exercício: `docker images` e `docker ps -a`.
2. **Dockerfile em camadas:** copiar `package.json` antes do código aproveita o cache. Exercício: mude um arquivo `.tsx` e rebuild; veja `CACHED`.
3. **Multi-stage build:** o Gohan compila no Node e entrega só o `dist` no Nginx (imagem pequena).
4. **Volumes:** a planilha fica fora do container. Exercício: `docker compose down`, suba de novo e confira que os cards continuam.
5. **Portas:** `3001:3000` = porta do seu PC : porta do container.
6. **Healthcheck:** `docker inspect -f '{{.State.Health.Status}}' kanban-pro`.
7. **Bash essencial no script:** `set -uo pipefail`, arrays, `case`, `curl -w '%{http_code}'`, `$(...)`, funções. Exercício: adicione um serviço novo na lista `SERVICOS`.
8. **Agendar:** `crontab -e` com `*/5 * * * * /caminho/monitorar.sh status >> ~/monitor.cron.log`.

## Saídas esperadas
- `./monitorar.sh status` mostra `OK` verde ou `FORA` vermelho por serviço.
- Falhas e reinícios ficam em `monitor.log`.

## Insights / Aprendizados
- Monitorar é checar **resposta real** (HTTP) e não só se o processo existe.
- Para produção de verdade, o Kanban deveria ter build próprio (`next start`/standalone) em vez de `dev`; fica como próximo passo.
