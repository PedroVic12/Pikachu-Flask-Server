# Kanban Pro (Next.js). Roda em modo dev porque next.config.js usa output:'export',
# que não suporta as rotas /api/excel/* em `next start`.
FROM node:20-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
ENV NEXT_TELEMETRY_DISABLED=1 \
    KANBAN_XLSX_PATH=/data/planilhas/kanban.xlsx \
    KANBAN_NOTES_DIR=/data/notas
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD wget -qO- http://127.0.0.1:3000/api/excel/load >/dev/null || exit 1
CMD ["npm", "run", "dev", "--", "-H", "0.0.0.0", "-p", "3000"]
