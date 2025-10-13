# Parte 4: Boxplot de precios por producto con Plotnine
import pandas as pd
from plotnine import *

# Cargar datos
df = pd.read_csv("dataset_productos_ecuador.csv")

# Seleccionar los 10 productos más comunes
top_products = df['producto'].value_counts().head(10).index.tolist()
df_top = df[df['producto'].isin(top_products)]

# Crear boxplot con puntos de dispersión
p_box = (
    ggplot(df_top, aes(x="producto", y="precio_final"))
    + geom_boxplot(fill="#84B48D", alpha=0.7, outlier_color="#B47C4E")
    + geom_jitter(width=0.15, alpha=0.5, color="#333333")
    + labs(
        title="Dispersión de precios por producto (Top 10)",
        x="Producto",
        y="Precio final"
    )
    + theme(
        axis_text_x=element_text(rotation=45, ha="right"),
        figure_size=(12, 6),
        text=element_text(size=10)
    )
)

# Mostrar el gráfico
print(p_box)

# Guardar a archivo
p_box.save("boxplot_precios_top10_plotnine.png", dpi=150)
