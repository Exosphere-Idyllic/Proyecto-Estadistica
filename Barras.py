# Parte 1: Gráfico de barras (Matplotlib) - Promedio de precio por producto y región
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("dataset_productos_ecuador.csv", parse_dates=["fecha"])

# Elegir top 10 productos por frecuencia
top_products = df['producto'].value_counts().head(10).index.tolist()
df_top = df[df['producto'].isin(top_products)]

# Promedio por producto y región
mean_prices = df_top.groupby(["producto","region"])["precio_final"].mean().unstack(fill_value=np.nan)

regions = mean_prices.columns.tolist()
x = np.arange(len(mean_prices.index))
width = 0.8 / max(1, len(regions))

plt.figure(figsize=(12,6))
for i, reg in enumerate(regions):
    plt.bar(x + (i - len(regions)/2)*width + width/2, mean_prices[reg], width=width, label=reg)
plt.xticks(x, mean_prices.index, rotation=45, ha='right')
plt.ylabel("Precio promedio (unidad)")
plt.title("Precio promedio por producto y región (top 10 productos)")
plt.legend(title="Región", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig("bar_precio_promedio_producto_region.png", dpi=150)
plt.show()
