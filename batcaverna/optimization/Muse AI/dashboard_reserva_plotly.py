"""Dashboard Plotly da reserva de emergência do Pedro.

Mesmos dados e equações da planilha "Reserva de emergência - Pedro".

Equações:
    E = soma dos gastos essenciais por mês
    M = E x 6                         (meta de 6 meses)
    F = M - S0                        (quanto falta)
    X = teto(F / A)                   (meses até a meta)
    S(x) = mínimo(M; S0 + A x)        (saldo após x meses)
    Progresso = S0 / M
    R = E + A                         (renda mensal necessária)
    A = F / X                         (aporte para um prazo X)
    A possível = máximo(0; Renda - E) (o que sobra para guardar)

Aporte = dinheiro que você guarda na reserva todo mês.
Não é o saldo que já está lá.

Rodar:
    python3 dashboard_reserva_plotly.py
"""

import math
from pathlib import Path

import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- Dados da planilha (09/12/2026) ---
GASTOS = {
    "Moradia": 835,
    "Condomínio": 500,
    "Contas de LUZ - ENEEL": 200,
    "Alimentação": 50,
    "Transporte": 200,
    "Saúde": 0,
    "Outros essenciais": 0,
}
S0 = 10            # saldo que já está na reserva (R$)
A = 1000           # aporte mensal planejado (R$/mês)
MESES_META = 6
RENDA_ALVO = 1700  # renda mensal de freelancer usada nos cenários (R$)

# --- Equações ---
E = sum(GASTOS.values())          # gastos essenciais/mês
M = E * MESES_META                # meta
F = M - S0                        # falta guardar
X = math.ceil(F / A)              # meses até a meta
PROGRESSO = S0 / M
RENDA_NECESSARIA = E + A

categorias = [nome for nome, valor in GASTOS.items() if valor > 0]
valores = [GASTOS[nome] for nome in categorias]

meses = list(range(X + 1))
saldo = [min(M, S0 + A * mes) for mes in meses]

prazos = [6, 11, 12, 18, 24]
aportes_prazo = [F / prazo for prazo in prazos]
rendas_prazo = [E + aporte for aporte in aportes_prazo]

cortes = [0, 0.10, 0.20, 0.30]
novos_gastos = [E * (1 - corte) for corte in cortes]
aportes_corte = [max(0, RENDA_ALVO - gasto) for gasto in novos_gastos]
meses_corte = [
    math.ceil(F / aporte) if aporte > 0 else None for aporte in aportes_corte
]

fig = make_subplots(
    rows=2,
    cols=3,
    specs=[
        [{"type": "xy"}, {"type": "domain"}, {"type": "xy"}],
        [{"type": "xy"}, {"type": "xy"}, {"type": "table"}],
    ],
    subplot_titles=[
        "Gastos essenciais por categoria",
        "Participação de cada gasto",
        f"Projeção: R$ {A:,.0f}/mês por {X} meses".replace(",", "."),
        "Aporte e renda necessários por prazo",
        f"Com renda de R$ {RENDA_ALVO:,.0f}: corte x aporte".replace(",", "."),
        "Equações e valores",
    ],
)

# 1) Barras por categoria
fig.add_trace(
    go.Bar(x=valores, y=categorias, orientation="h", marker_color="#8a9a5b"),
    row=1, col=1,
)

# 2) Rosca de participação
fig.add_trace(
    go.Pie(labels=categorias, values=valores, hole=0.45),
    row=1, col=2,
)

# 3) Projeção do saldo
fig.add_trace(
    go.Scatter(x=meses, y=saldo, mode="lines+markers", name="Saldo acumulado",
               line=dict(color="#8a9a5b")),
    row=1, col=3,
)
fig.add_trace(
    go.Scatter(x=meses, y=[M] * len(meses), mode="lines", name="Meta",
               line=dict(color="#a0522d", dash="dash")),
    row=1, col=3,
)

# 4) Cenários por prazo
fig.add_trace(
    go.Bar(x=[f"{p} meses" for p in prazos], y=aportes_prazo,
           name="Aporte necessário", marker_color="#8a9a5b"),
    row=2, col=1,
)
fig.add_trace(
    go.Bar(x=[f"{p} meses" for p in prazos], y=rendas_prazo,
           name="Renda necessária", marker_color="#c9b8a3"),
    row=2, col=1,
)

# 5) Corte de gastos com renda alvo
fig.add_trace(
    go.Bar(
        x=[f"{int(c * 100)}% de corte" for c in cortes],
        y=aportes_corte,
        name="Aporte possível",
        marker_color="#8a9a5b",
        text=[
            f"{m} meses" if m else "não atinge"
            for m in meses_corte
        ],
        textposition="outside",
    ),
    row=2, col=2,
)

# 6) Tabela de equações
def brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

fig.add_trace(
    go.Table(
        header=dict(values=["Equação", "Valor"], fill_color="#8a9a5b",
                    font=dict(color="white")),
        cells=dict(values=[
            [
                "E = soma dos gastos essenciais",
                "M = E x 6 (meta)",
                "S0 = saldo já guardado",
                "F = M - S0 (falta)",
                "A = aporte mensal",
                "X = teto(F / A) (meses)",
                "Progresso = S0 / M",
                "R = E + A (renda necessária)",
                f"Sobra com renda de {brl(RENDA_ALVO)}",
                f"Aporte de {brl(RENDA_ALVO)}/mês: meses",
            ],
            [
                brl(E), brl(M), brl(S0), brl(F), brl(A),
                f"{X} meses", f"{PROGRESSO * 100:.2f}%",
                brl(RENDA_NECESSARIA), brl(RENDA_ALVO - E),
                f"{math.ceil(F / RENDA_ALVO)} meses",
            ],
        ]),
    ),
    row=2, col=3,
)

fig.update_layout(
    title=(
        f"Reserva de emergência — meta de {brl(M)} "
        f"({MESES_META} meses x {brl(E)})"
    ),
    template="plotly_white",
    height=900,
    showlegend=True,
)
fig.update_xaxes(title_text="R$/mês", row=1, col=1)
fig.update_xaxes(title_text="Meses", row=1, col=3)
fig.update_yaxes(title_text="R$", row=1, col=3)
fig.update_yaxes(title_text="R$/mês", row=2, col=1)
fig.update_yaxes(title_text="Aporte possível (R$/mês)", row=2, col=2)

saida = Path(__file__).with_name("dashboard_reserva_plotly.html")
fig.write_html(saida, include_plotlyjs=True, full_html=True)

print(f"E (gastos essenciais/mês) = {brl(E)}")
print(f"M (meta) = {brl(M)} | S0 = {brl(S0)} | F (falta) = {brl(F)}")
print(f"A (aporte) = {brl(A)}/mês -> X = {X} meses")
print(f"Renda necessária R = E + A = {brl(RENDA_NECESSARIA)}/mês")
print(f"Com renda de {brl(RENDA_ALVO)}: sobra {brl(RENDA_ALVO - E)} após os essenciais")
print(f"Dashboard salvo em: {saida}")
