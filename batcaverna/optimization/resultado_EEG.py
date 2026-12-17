import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Carregamento dos dados extraídos do histograma do PDF (Página 1)
data = {
    'Banda': ['Delta', 'Theta', 'Alfa', 'Beta 1', 'Beta 2', 'Beta 3'],
    'Freq. (Hz)': [
        '0.3 - 4.0',
        '4.0 - 7.9',
        '8.0 - 12.5',
        '12.6 - 19.9',
        '20.0 - 26.0',
        '26.1 - 33.0',
    ],
    'Amplitude (µV)': [100.0, 22.6, 18.8, 12.5, 7.5, 3.7],
}

df = pd.DataFrame(data)

# 2. Processamento Quantitativo (Potência proporcional a A^2)
df['Potência (µV²)'] = df['Amplitude (µV)'] ** 2
potencia_total = df['Potência (µV²)'].sum()
df['Potência Rel. (%)'] = (df['Potência (µV²)'] / potencia_total) * 100

# 3. Criando um painel integrado de visualização (1 linha x 3 colunas)
fig = plt.figure(figsize=(18, 5.5))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.2])

ax_bar = fig.add_subplot(gs[0, 0])
ax_pie = fig.add_subplot(gs[0, 1])
ax_table = fig.add_subplot(gs[0, 2])

colors = ['#2b5c8f', '#4682b4', '#6baed6', '#9ecae1', '#c6dbef', '#deebf7']

# --- SUBPLOT 1: GRÁFICO DE BARRAS ---
bars = ax_bar.bar(
    df['Banda'], df['Amplitude (µV)'], color=colors, edgecolor='black', lw=0.8
)
ax_bar.set_title(
    'Amplitude Absoluta por Banda (µV)', fontsize=11, weight='bold', pad=12
)
ax_bar.set_ylabel('Amplitude (µV)')
ax_bar.set_ylim(0, 115)
ax_bar.grid(axis='y', linestyle='--', alpha=0.5)

# Rótulos de valor no topo das barras
for bar in bars:
  yval = bar.get_height()
  ax_bar.text(
      bar.get_x() + bar.get_width() / 2.0,
      yval + 1.5,
      f'{yval:.1f}',
      ha='center',
      va='bottom',
      fontsize=8.5,
  )

# --- SUBPLOT 2: GRÁFICO DE PIZZA ---
explode = (0.05, 0, 0, 0, 0, 0)
wedges, texts, autotexts = ax_pie.pie(
    df['Potência Rel. (%)'],
    explode=explode,
    labels=df['Banda'],
    autopct='%1.1f%%',
    pctdistance=0.75,
    startangle=140,
    colors=colors,
    shadow=True,
    textprops=dict(color='black', fontsize=9),
)

for autotext in autotexts:
  autotext.set_color('white')
  autotext.set_weight('bold')

ax_pie.set_title(
    'Distribuição da Potência Relativa (%)', fontsize=11, weight='bold', pad=12
)

# --- SUBPLOT 3: TABELA QUANTITATIVA ---
ax_table.axis('off')

table_data = []
for idx, row in df.iterrows():
  table_data.append([
      row['Banda'],
      row['Freq. (Hz)'],
      f"{row['Amplitude (µV)']:.1f}",
      f"{row['Potência (µV²)']:.1f}",
      f"{row['Potência Rel. (%)']:.2f}%",
  ])

table_data.append(
    ['Total', '-', '-', f'{potencia_total:.1f}', '100.00%']
)

headers = [
    'Banda',
    'Freq. (Hz)',
    'Amp. (µV)',
    'Potência (µV²)',
    'Pot. Relativa (%)',
]

table = ax_table.table(
    cellText=table_data,
    colLabels=headers,
    loc='center',
    cellLoc='center',
    colWidths=[0.18, 0.22, 0.18, 0.22, 0.22],
)

table.auto_set_font_size(False)
table.set_fontsize(8.5)
table.scale(1.0, 1.6)

# Estilização do cabeçalho e da linha final de Total
for (row, col), cell in table.get_celld().items():
  if row == 0:
    cell.set_facecolor('#2b5c8f')
    cell.set_text_props(color='white', weight='bold')
  elif row == len(table_data):
    cell.set_facecolor('#e6ecf2')
    cell.set_text_props(weight='bold')

ax_table.set_title(
    'Resumo Quantitativo do Exame', fontsize=11, weight='bold', pad=12
)

plt.tight_layout()
plt.show()
