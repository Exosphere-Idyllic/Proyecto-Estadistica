import pandas as pd
from plotnine import *

# Cargar el dataset
df = pd.read_csv(r"C:\Users\USER\Documents\Code\Estadistica Analitica\Proyecto Estadistica\Datasets\dataset_productos_ecuador.csv")

# Calcular ingreso total por producto
product_income = (
    df.groupby("producto")["ingreso_total"]
    .sum()
    .reset_index()
    .sort_values("ingreso_total", ascending=False)
)

# Calcular acumulado y porcentaje
product_income["cum_income"] = product_income["ingreso_total"].cumsum()
product_income["cum_pct"] = 100 * product_income["cum_income"] / product_income["ingreso_total"].sum()

# Gráfico de Pareto (barras + línea acumulada)
max_income = product_income["ingreso_total"].max()

p_pareto = (
    ggplot(product_income, aes(x="reorder(producto, -ingreso_total)"))
    + geom_bar(aes(y="ingreso_total"), stat="identity", fill="#84B48D", alpha=0.8)
    + geom_line(aes(y=product_income["cum_pct"] * max_income / 100), color="#B47C4E", size=1.2, group=1)
    + geom_point(aes(y=product_income["cum_pct"] * max_income / 100), color="#B47C4E", size=2)
    + labs(
        x="Producto",
        y="Ingreso total / % acumulado (escala combinada)",
        title="Gráfico de Pareto: Productos por Ingreso Total"
    )
    + theme(
        axis_text_x=element_text(rotation=45, ha="right"),
        figure_size=(12, 6),
        text=element_text(size=10)
    )
)

# Mostrar el gráfico
p_pareto.show()
