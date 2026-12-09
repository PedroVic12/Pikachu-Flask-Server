# Kanban Pro 2025 (Next.js) — Batcaverna

## Objetivo
Aplicação web de organização de projetos e rotina (Kanban + planner + painéis), com os dados
salvos em planilha Excel e notas Markdown, para reduzir a carga mental e manter o foco.

## Contexto / Tecnologias
- **Next.js 13 (App Router) + React 18 + Tailwind CSS**, ícones `lucide-react`.
- **Persistência local:** `batcaverna/planilhas/kanban.xlsx` (aba `Projetos`) + uma nota `.md` por card em `batcaverna/notas/`.
- **Camada de repositório:** [`app/controllers/Repository.jsx`](app/controllers/Repository.jsx) (categorias, colunas, exportar/importar XLSX), [`app/controllers/excelSafe.js`](app/controllers/excelSafe.js) (limpeza de texto e nomes de arquivo).
- **Cards:** [`app/widgets/KanbanContainer.jsx`](app/widgets/KanbanContainer.jsx) e [`app/widgets/CardHoverPreview.jsx`](app/widgets/CardHoverPreview.jsx).

## Rotas e telas

### Páginas (Next.js)
| Rota | Arquivo | O que faz |
|---|---|---|
| `/` | `app/page.jsx` | Aplicação principal com navegação interna entre as telas abaixo |
| `/dashboard` | `app/dashboard/page.jsx` | Portal de entrada com atalhos para as funcionalidades |
| `/projects` | `app/projects/page.jsx` | Lista de projetos vinda da API Flask (`/api/projects`) |
| `/api-data` | `app/api-data/page.jsx` | CRM Floricultura (dados da API) |

### Telas internas de `/` (`currentScreen`)
| Tela | Título | Uso |
|---|---|---|
| `dashboard` | Dashboard Geral | Gráficos por categoria e status |
| `kanban` | Quadro Kanban PRO | Arrastar e soltar cards entre colunas; editar markdown de cada card |
| `planner` | Planner ONS & PVRV Web DEV Core | Planejamento dos módulos de trabalho (AppBar com abas) |
| `projects` | Gerenciamento de Projetos | Visão de tabela dos projetos |
| `api-data` | CRM Floricultura | Dados externos da API |
| `protocolo-saude-mental` | Protocolo de Saúde Mental | Rotina e protocolos de cuidado |
| `dashboard-MUST-SP` | Dashboard MUST-SP | Painel de dados MUST-SP |

### Rotas de API
| Rota | Método | Função |
|---|---|---|
| `/api/excel/load` | GET | Lê `kanban.xlsx` e as notas `.md` e devolve os cards |
| `/api/excel/save` | POST | Grava as notas `.md` e regrava `kanban.xlsx` (coluna `Conteúdo` guarda o nome da nota) |
| `/api/floricultura/clientes` | GET | Dados do CRM Floricultura |

## Recursos do Kanban
- **Preview ao passar o mouse:** em cada card, depois de ~0,5 s abre um modal com o markdown renderizado e rolagem própria.
- **Contagem de linhas:** cada card mostra, em letra pequena, quantas linhas tem a nota.
- **Checklist:** `- [ ]` e `- [x]` no markdown viram barra de progresso no card.
- **Ordenação por coluna:** recentes, menos concluídos, mais concluídos.
- **Aviso de limite (WIP):** passando de 4 cards em `in progress`, o app mostra um alerta.
- **Categorias e colunas:** edite `CATEGORIES` e `STATUS_COLUMNS` em `Repository.jsx`. Mudar `label`/`emoji` é seguro; mudar a **chave** exige migrar os cards já salvos.

## Como executar
```bash
cd frontend/project_kanban_pro_2025
npm install
npm run dev   # http://localhost:3000
```
O backend Flask é necessário apenas para `/projects`; o Kanban funciona só com a planilha local.

## Painel de voz e GUI (dashboard_tempo)
Em `Jedi-CyberPunk/PVRV/JOBS/Projetos-Github/dashboard_tempo`:
```bash
python3 resumo_projetos.py --falar   # lê kanban.xlsx, gera texto e fala com o Kokoro
love gui_lua                         # GUI: resumo, mapa mental e árvore de diretórios
```
O script conta PDF/Excel/Quarto, lê o `kanban.xlsx` e compara os cards em andamento com o limite de três.

## Como usar para organizar a rotina e reduzir a ansiedade cognitiva
1. **Descarregue a cabeça no card:** tudo o que está solto vira um card com um checklist em markdown. A mente para de "segurar" a lista.
2. **Limite o que está em andamento:** no máximo **3** cards em `in progress`. O resto fica em `to do` ou `projetos parados`; parar um projeto é uma decisão, não uma falha.
3. **Post-it de 3 itens:** cada manhã escolha 3 metas. Concluindo as 3, o expediente acabou.
4. **Quebre em passos de 15 a 25 minutos:** itens de checklist pequenos dão progresso visível (barra do card) e combinam com Pomodoro.
5. **Use as categorias como contextos:** UFF primeiro, depois saúde, depois projetos pessoais (máx. 2 ativos).
6. **Ouça o resumo da manhã:** `python3 resumo_projetos.py --falar` diz quantos projetos estão em andamento e avisa se passou do limite, sem precisar abrir nada.
7. **Revisão de sexta:** olhe a coluna `completed`, o que travou e escolha o Top 3 da próxima semana. Use o mapa mental da GUI para ver onde está a sobrecarga.
8. **Notas longas viram arquivos:** acima de ~200 linhas, edite no VS Code; o card guarda o resumo.
9. **Sinais de sobrecarga:** mais de 3 em andamento, cards parados há semanas, checklists nunca concluídos. Quando aparecerem, mova cards para `projetos parados` antes de começar algo novo.

## Insights / Aprendizados
- Fonte única de dados (planilha + notas) facilita ligar outras ferramentas (script de voz, GUI Lua).
- Texto com limpeza (`excelSafe.js`) evita erro de caracteres ao salvar/exportar.