#!/usr/bin/env bash
# monitorar.sh — monitora seus projetos (HTTP + containers Docker).
# Uso:
#   ./monitorar.sh status            # verifica agora
#   ./monitorar.sh watch [segundos]  # loop contínuo (padrão 60s), reinicia container que cair
#   ./monitorar.sh logs <servico>    # últimas linhas do container (kanban | gohan)
#   ./monitorar.sh restart <servico> # reinicia um container
set -uo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="${LOG_FILE:-$DIR/monitor.log}"

# nome|url|container  (edite para adicionar seus projetos)
SERVICOS=(
  "kanban|http://localhost:3001/api/excel/load|kanban-pro"
  "gohan|http://localhost:8080/|gohan-app"
)

verde() { printf '\033[32m%s\033[0m' "$1"; }
vermelho() { printf '\033[31m%s\033[0m' "$1"; }
agora() { date '+%Y-%m-%d %H:%M:%S'; }
registrar() { echo "[$(agora)] $*" >> "$LOG_FILE"; }
tem_docker() { command -v docker >/dev/null 2>&1; }

# retorna 0 se a URL responde com código 2xx/3xx
checar_http() {
  local codigo
  codigo=$(curl -s -o /dev/null -m 5 -w '%{http_code}' "$1" || echo 000)
  [[ "$codigo" =~ ^[23] ]]
}

estado_container() {
  tem_docker || { echo "sem-docker"; return; }
  docker inspect -f '{{.State.Status}}' "$1" 2>/dev/null || echo "inexistente"
}

cmd_status() {
  local falhas=0
  printf '%-10s %-8s %-14s %s\n' SERVICO HTTP CONTAINER URL
  for linha in "${SERVICOS[@]}"; do
    IFS='|' read -r nome url container <<< "$linha"
    local http estado
    if checar_http "$url"; then http=$(verde OK); else http=$(vermelho FORA); falhas=$((falhas + 1)); fi
    estado=$(estado_container "$container")
    printf '%-10s %-17s %-14s %s\n' "$nome" "$http" "$estado" "$url"
  done
  echo
  echo "Disco (/):  $(df -h / | awk 'NR==2 {print $5 " usado, " $4 " livre"}')"
  echo "Memória:    $(LC_ALL=C free -h | awk '/^Mem:/ {print $3 " usados de " $2}')"
  return "$falhas"
}

cmd_logs() {
  local alvo="${1:-}"
  [[ -z "$alvo" ]] && { echo "Informe o serviço: kanban | gohan"; exit 1; }
  for linha in "${SERVICOS[@]}"; do
    IFS='|' read -r nome _ container <<< "$linha"
    [[ "$nome" == "$alvo" ]] && { docker logs --tail 50 "$container"; return; }
  done
  echo "Serviço desconhecido: $alvo"; exit 1
}

cmd_restart() {
  local alvo="${1:-}"
  for linha in "${SERVICOS[@]}"; do
    IFS='|' read -r nome _ container <<< "$linha"
    if [[ "$nome" == "$alvo" ]]; then
      docker restart "$container" && registrar "reiniciado manualmente: $nome"; return
    fi
  done
  echo "Serviço desconhecido: $alvo"; exit 1
}

cmd_watch() {
  local intervalo="${1:-60}"
  echo "Monitorando a cada ${intervalo}s. Log em $LOG_FILE (Ctrl+C para sair)"
  while true; do
    for linha in "${SERVICOS[@]}"; do
      IFS='|' read -r nome url container <<< "$linha"
      if checar_http "$url"; then
        registrar "OK    $nome"
      else
        registrar "FALHA $nome ($url)"
        if tem_docker; then
          docker restart "$container" >/dev/null 2>&1 && registrar "AÇÃO  $nome reiniciado"
        fi
      fi
    done
    sleep "$intervalo"
  done
}

case "${1:-status}" in
  status)  cmd_status ;;
  watch)   cmd_watch "${2:-60}" ;;
  logs)    cmd_logs "${2:-}" ;;
  restart) cmd_restart "${2:-}" ;;
  *) sed -n '2,8p' "${BASH_SOURCE[0]}" ;;
esac
