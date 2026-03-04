import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# #Se carga el dataset
# ==============================

df = pd.read_csv(r"C:\Users\orega\Downloads\living6.csv")

print("\n=== PRIMERAS FILAS ===")
print(df.head())

print("\n=== INFORMACIÓN GENERAL ===")
print(df.info())

# ==============================
# se revisan los datos
# ==============================

print("\nNro. de Filas:", df.shape[0])
print("Nro. de Columnas:", df.shape[1])

# Promedio del costo de vida
costo_promedio = df["Cost of living, 2017"].mean()
print("Costo de vida promedio:", round(costo_promedio, 2))

# País con costo más alto
pais_mas_alto = df.loc[df["Cost of living, 2017"].idxmax()]
print("\nPaís con costo más alto:", pais_mas_alto["Countries"])
print("Valor:", pais_mas_alto["Cost of living, 2017"])

# País con costo más bajo
pais_mas_bajo = df.loc[df["Cost of living, 2017"].idxmin()]
print("\nPaís con costo más bajo:", pais_mas_bajo["Countries"])
print("Valor:", pais_mas_bajo["Cost of living, 2017"])

# Perú
peru = df[df["Countries"] == "Peru"]

if not peru.empty:
    print("\nCosto de Vida en Perú:", peru["Cost of living, 2017"].values[0])
    print("Ranking de Perú:", peru["Global rank"].values[0])
else:
    print("\nNo se encontró Perú en el dataset.")

# ==============================
#se usa la libreria matplotlib para crear los graficos 
# ==============================

COST = "Cost of living, 2017"

# ── GRÁFICO 1: Top 10 países con costo de vida MÁS ALTO ──
top10_high = df.nlargest(10, COST).sort_values(COST)

fig1, ax1 = plt.subplots(figsize=(12, 7))
bars = ax1.barh(top10_high["Countries"], top10_high[COST],
                color=plt.cm.Reds(np.linspace(0.3, 0.9, 10)), edgecolor="white")
ax1.set_xlabel("Índice de Costo de Vida (2017)", fontsize=12, fontweight="bold")
ax1.set_title("Top 10 Países con el Costo de Vida MÁS ALTO", fontsize=15, fontweight="bold", pad=15)
for bar, val in zip(bars, top10_high[COST]):
    ax1.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
             f"{val:.1f}", va="center", fontsize=10, fontweight="bold")
ax1.set_xlim(0, top10_high[COST].max() * 1.15)
ax1.spines[["top", "right"]].set_visible(False)
plt.tight_layout()

# ── GRÁFICO 2: Top 10 países con costo de vida MÁS BAJO ──
top10_low = df.nsmallest(10, COST).sort_values(COST, ascending=False)

fig2, ax2 = plt.subplots(figsize=(12, 7))
bars = ax2.barh(top10_low["Countries"], top10_low[COST],
                color=plt.cm.Greens(np.linspace(0.3, 0.9, 10)), edgecolor="white")
ax2.set_xlabel("Índice de Costo de Vida (2017)", fontsize=12, fontweight="bold")
ax2.set_title("Top 10 Países con el Costo de Vida MÁS BAJO", fontsize=15, fontweight="bold", pad=15)
for bar, val in zip(bars, top10_low[COST]):
    ax2.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
             f"{val:.1f}", va="center", fontsize=10, fontweight="bold")
ax2.set_xlim(0, top10_low[COST].max() * 1.3)
ax2.spines[["top", "right"]].set_visible(False)
plt.tight_layout()

# ── GRÁFICO 3: Costo de vida en países de AMÉRICA ──
america = df[df["Continent"].str.strip() == "America"].sort_values(COST, ascending=True)

fig3, ax3 = plt.subplots(figsize=(14, 10))
colors_am = plt.cm.Blues(np.linspace(0.25, 0.85, len(america)))
bars = ax3.barh(america["Countries"], america[COST], color=colors_am, edgecolor="white")
ax3.set_xlabel("Índice de Costo de Vida (2017)", fontsize=12, fontweight="bold")
ax3.set_title("Costo de Vida en Países de América", fontsize=15, fontweight="bold", pad=15)
for bar, val in zip(bars, america[COST]):
    ax3.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
             f"{val:.1f}", va="center", fontsize=9, fontweight="bold")
ax3.set_xlim(0, america[COST].max() * 1.12)
avg_am = america[COST].mean()
ax3.axvline(avg_am, color="#8E44AD", linestyle="--", linewidth=2, label=f"Promedio América: {avg_am:.1f}")
ax3.legend(fontsize=11, loc="lower right")
ax3.spines[["top", "right"]].set_visible(False)
plt.tight_layout()


# ── Mostrar todos los gráficos ──
plt.show()