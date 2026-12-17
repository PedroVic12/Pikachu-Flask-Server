"""Gráficos da reserva de emergência do Pedro.

Edite os valores abaixo quando a planilha mudar e rode:
    python3 graficos_reserva_emergencia.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# Dados lidos da planilha "Reserva de emergência - Pedro" em 09/12/2026.
GASTOS = {
    "Moradia": 835,
    "Condomínio": 500,
    "Contas de LUZ - ENEEL": 200,
    "Alimentação": 50,
    "Transporte": 200,
    "Saúde": 0,
    "Outros essenciais": 0,
}
JA_GUARDADO = 10
APORTE_MENSAL = 1000
MESES_META = 6

total_mensal = sum(GASTOS.values())
meta = total_mensal * MESES_META
meses = list(range(0, 12))
acumulado = [min(meta, JA_GUARDADO + APORTE_MENSAL * mes) for mes in meses]

reais = FuncFormatter(lambda valor, _: f"R$ {valor:,.0f}".replace(",", "."))

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.patch.set_facecolor("#f7f3ec")

# 1) Barras por categoria
categorias = [nome for nome, valor in GASTOS.items() if valor > 0]
valores = [GASTOS[nome] for nome in categorias]
axes[0].barh(categorias[::-1], valores[::-1], color="#8a9a5b")
axes[0].set_title("Gastos essenciais por categoria")
axes[0].set_xlabel("R$ por mês")
axes[0].set_xlim(0, 980)
axes[0].xaxis.set_major_formatter(reais)
for i, valor in enumerate(valores[::-1]):
    axes[0].text(valor + 15, i, f"R$ {valor:,.0f}".replace(",", "."), va="center")

# 2) Participação de cada gasto
axes[1].pie(
    valores,
    labels=categorias,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.45, "edgecolor": "white"},
)
axes[1].set_title("Participação de cada gasto essencial")

# 3) Projeção até a meta
axes[2].plot(meses, acumulado, marker="o", color="#8a9a5b", label="Guardado acumulado")
axes[2].axhline(meta, color="#a0522d", linestyle="--", label="Meta")
axes[2].set_title("Projeção da reserva de emergência")
axes[2].set_xlabel("Meses")
axes[2].set_ylabel("R$")
axes[2].yaxis.set_major_formatter(reais)
axes[2].grid(alpha=0.25)
axes[2].legend()

for ax in axes:
    ax.set_facecolor("#f7f3ec")

fig.suptitle(
    f"Reserva de emergência: meta de R\\$ {meta:,.0f} "
    f"({MESES_META} meses x R\\$ {total_mensal:,.0f})".replace(",", "."),
    fontsize=15,
    fontweight="bold",
)
fig.tight_layout(rect=[0, 0, 1, 0.94])

saida = Path(__file__).with_name("graficos_reserva_emergencia.png")
fig.savefig(saida, dpi=200, facecolor=fig.get_facecolor())
print(f"Total mensal: R$ {total_mensal:,.2f}")
print(f"Meta: R$ {meta:,.2f}")
print(f"Gráfico salvo em: {saida}")
