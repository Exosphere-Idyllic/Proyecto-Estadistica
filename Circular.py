# Parte 2: Gráfico circular (Matplotlib) - Distribución porcentual de categorías
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset_productos_ecuador.csv", parse_dates=["fecha"])

cat_counts = df['categoria'].value_counts()
plt.figure(figsize=(8,8))
plt.pie(cat_counts.values, labels=cat_counts.index, autopct='%1.1f%%')
plt.title("Distribución porcentual de categorías (por conteo de registros)")
plt.tight_layout()
plt.savefig("pie_categoria_porcentual.png", dpi=150)
plt.show()
