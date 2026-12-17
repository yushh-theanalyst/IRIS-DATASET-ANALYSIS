

from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

import plotly.express as px
import seaborn as sns


df = sns.load_dataset("iris")

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP]
)


app.layout = dbc.Container([

    html.H1(
        "Iris Dataset Analysis Dashboard",
        className="text-center mt-4 mb-4"
    ),

    html.Hr(),


    html.Label("Select Flower Species:"),

    dcc.Dropdown(
        id="species-dropdown",
        options=[
            {"label": "All Species", "value": "All"},
            {"label": "Setosa", "value": "setosa"},
            {"label": "Versicolor", "value": "versicolor"},
            {"label": "Virginica", "value": "virginica"}
        ],
        value="All",
        clearable=False
    ),

    html.Br(),


    dcc.Graph(id="iris-graph"),

    html.Hr(),

    html.H3("Dataset Preview"),


    dbc.Table.from_dataframe(
        df.head(10),
        striped=True,
        bordered=True,
        hover=True
    )

], fluid=True)



@app.callback(
    Output("iris-graph", "figure"),
    Input("species-dropdown", "value")
)

def update_app(selected_species):

    # Filter Dataset
    if selected_species == "All":
        filtered_df = df
    else:
        filtered_df = df[df["species"] == selected_species]


    fig = px.scatter(
        filtered_df,
        x="sepal_length",
        y="sepal_width",
        color="species",
        size="petal_length",
        hover_data=["petal_width"],
        title="Sepal Length vs Sepal Width"
    )

    return fig


if __name__ == "__main__":
    app.run(debug=True)
