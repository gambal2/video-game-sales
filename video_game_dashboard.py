"""Interactive dashboard of global video game sales (Dash).

Run with:  python video_game_dashboard.py   then open http://127.0.0.1:8050
"""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

DATA_FILE = Path(__file__).parent / "vgchartz-2024.csv"

CATEGORIES = {"Title": "Title", "Genre": "Genre", "Publisher": "Publisher",
              "Developer": "Developer", "console": "Console"}
MEASURES = {"total_sales": "Total", "jp_sales": "Japan", "na_sales": "North America",
            "pal_sales": "PAL (Europe & Africa)", "other_sales": "Other regions"}

BLUE, INK, MUTED, GRID = "#257de0", "#191919", "#666666", "#e7e7e7"
FONT = "system-ui, -apple-system, 'Segoe UI', sans-serif"


def load_games():
    df = pd.read_csv(DATA_FILE, parse_dates=["release_date", "last_update"])
    df = df.rename(columns={"title": "Title", "genre": "Genre",
                            "publisher": "Publisher", "developer": "Developer"})
    df["release_year"] = df["release_date"].dt.year.astype("Int64")
    return df


def style(fig, title):
    fig.update_layout(
        template="plotly_white", height=460, showlegend=False,
        title=dict(text=title, x=0, xref="container", pad=dict(l=16), font=dict(size=17, color=INK)),
        font=dict(family=FONT, size=13, color=MUTED),
        margin=dict(l=16, r=48, t=64, b=48), hoverlabel=dict(bgcolor="white", font_color=INK),
    )
    return fig


def annual_figure(df, measure):
    """Line chart of a sales measure by release year, with the peak labelled."""
    yearly = df.groupby("release_year")[measure].sum(min_count=1).dropna()
    years, values = yearly.index.astype(int).tolist(), yearly.round(2).tolist()
    peak = int(yearly.idxmax())

    fig = go.Figure(go.Scatter(
        x=years, y=values, mode="lines", line=dict(color=BLUE, width=2),
        hovertemplate="<b>%{y:,.2f}M</b> copies<extra></extra>"))
    fig.add_scatter(
        x=[peak], y=[round(yearly[peak], 2)], mode="markers+text", hoverinfo="skip",
        marker=dict(color=BLUE, size=9, line=dict(color="white", width=2)),
        text=[f"{peak}: {yearly[peak]:,.1f}M"], textposition="top center",
        textfont=dict(color=INK), cliponaxis=False)
    fig.update_xaxes(title="Release year", showgrid=False, range=[1976, 2021],
                     showspikes=True, spikemode="across", spikethickness=1,
                     spikedash="solid", spikecolor="#c2c2c2")
    fig.update_yaxes(title="Copies sold (millions)", rangemode="tozero", gridcolor=GRID)
    fig.update_layout(hovermode="x unified")
    return style(fig, f"{MEASURES[measure]} sales by release year")


def top10_figure(df, category, measure):
    """Horizontal bar chart of the ten best sellers in a category."""
    top = df.groupby(category)[measure].sum().nlargest(10)
    fig = go.Figure(go.Bar(
        x=top.round(2).tolist(), y=top.index.tolist(), orientation="h",
        marker=dict(color=BLUE, cornerradius=4), text=[f"{v:,.1f}" for v in top],
        textposition="outside", textfont=dict(color=INK), cliponaxis=False,
        hovertemplate="%{y}<br><b>%{x:,.2f}M</b> copies<extra></extra>"))
    fig.update_xaxes(title="Copies sold (millions)", gridcolor=GRID)
    fig.update_yaxes(type="category", autorange="reversed", automargin=True, ticksuffix="  ")
    fig.update_layout(bargap=0.3)
    return style(fig, f"Top 10 by {CATEGORIES[category].lower()}: {MEASURES[measure]} sales")


games = load_games()
app = Dash(__name__, title="Global Video Game Sales")

CARD = {"background": "white", "border": f"1px solid {GRID}", "borderRadius": 8,
        "flex": "1 1 520px", "minWidth": 0, "overflow": "hidden"}
LABEL = {"fontWeight": 600, "fontSize": 13, "marginBottom": 6, "display": "block"}

app.layout = html.Div(
    style={"fontFamily": FONT, "color": INK, "background": "#f9f9f9", "padding": 24},
    children=[
        html.H1("Global Video Game Sales", style={"margin": "0 0 20px", "fontSize": 26}),
        html.Div(style={"display": "flex", "flexWrap": "wrap", "gap": 32, "marginBottom": 20},
                 children=[
            html.Div([
                html.Label("Bar chart category", htmlFor="category", style=LABEL),
                dcc.Dropdown(id="category", options=CATEGORIES, value="Title",
                             clearable=False, searchable=False, style={"width": 220}),
            ]),
            html.Div([
                html.Span("Sales figures (both charts)", style=LABEL),
                dcc.RadioItems(id="measure", options=MEASURES, value="total_sales", inline=True,
                               labelStyle={"marginRight": 18, "lineHeight": "36px"},
                               inputStyle={"marginRight": 6}),
            ]),
        ]),
        html.Div(style={"display": "flex", "flexWrap": "wrap", "gap": 16}, children=[
            html.Div(dcc.Graph(id="annual", config={"displayModeBar": False}), style=CARD),
            html.Div(dcc.Graph(id="top10", config={"displayModeBar": False}), style=CARD),
        ]),
        html.P("Source: VGChartz 2024. Sales data is sparse after 2018, so the final drop "
               "reflects missing data, not the market.",
               style={"color": MUTED, "fontSize": 13, "marginBottom": 0}),
    ])


@app.callback(Output("annual", "figure"), Input("measure", "value"))
def update_annual(measure):
    return annual_figure(games, measure)


@app.callback(Output("top10", "figure"), Input("category", "value"), Input("measure", "value"))
def update_top10(category, measure):
    return top10_figure(games, category, measure)


if __name__ == "__main__":
    app.run(debug=False)
