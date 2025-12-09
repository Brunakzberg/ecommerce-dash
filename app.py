
import pandas as pd
import dash
from dash import html, dcc
import plotly.express as px

df = pd.read_csv("ecommerce_estatistica.csv")

app = dash.Dash(__name__)

numeric_cols = df.select_dtypes(include='number').columns.tolist()
cat_cols = df.select_dtypes(include=['object','category']).columns.tolist()

x_col = numeric_cols[0]
y_col = numeric_cols[1] if len(numeric_cols) > 1 else numeric_cols[0]
cat_col = cat_cols[0] if len(cat_cols) > 0 else None

fig_hist = px.histogram(df, x=x_col, title=f"Histograma de {x_col}")
fig_scatter = px.scatter(df, x=x_col, y=y_col, title=f"Dispersão {y_col} vs {x_col}")
fig_heatmap = px.imshow(df[numeric_cols].corr(), text_auto=True, title="Mapa de Calor")
fig_density = px.density_contour(df, x=x_col, y=y_col, title="Densidade")
fig_reg = px.scatter(df, x=x_col, y=y_col, trendline="ols", title="Regressão Linear")

app.layout = html.Div([
    html.H1("Dashboard - Projeto Ecommerce"),
    dcc.Graph(figure=fig_hist),
    dcc.Graph(figure=fig_scatter),
    dcc.Graph(figure=fig_heatmap),
    dcc.Graph(figure=fig_density),
    dcc.Graph(figure=fig_reg),
])

if __name__ == "__main__":
    app.run_server(debug=True)
