import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

print("Loading dataset...")

df = pd.read_csv("spacex_cleaned.csv")

app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1("SpaceX Launch Dashboard", style={'textAlign': 'center'}),

    dcc.Dropdown(
        id='site-dropdown',
        options=[
            {'label': 'All Sites', 'value': 'ALL'}
        ] + [{'label': site, 'value': site} for site in df['launchpad'].unique()],
        value='ALL',
        placeholder="Select Launch Site"
    ),

    dcc.Graph(id='success-pie-chart'),

    html.Br(),

    dcc.Graph(id='payload-scatter-chart')
])


@app.callback(
    Output('success-pie-chart', 'figure'),
    Input('site-dropdown', 'value')
)

def update_pie(selected_site):
    if selected_site == 'ALL':
        fig = px.pie(df, names='launchpad', title='Launch Success by Site')
    else:
        filtered_df = df[df['launchpad'] == selected_site]
        fig = px.pie(filtered_df, names='success', title=f'Success for {selected_site}')
    return fig


@app.callback(
    Output('payload-scatter-chart', 'figure'),
    Input('site-dropdown', 'value')
)

def update_scatter(selected_site):
    if selected_site == 'ALL':
        fig = px.scatter(df, x="success", y="launchpad",
                         title="Launch Outcome Distribution")
    else:
        filtered_df = df[df['launchpad'] == selected_site]
        fig = px.scatter(filtered_df, x="success", y="launchpad",
                         title=f"Launch Outcome for {selected_site}")
    return fig


if __name__ == '__main__':
    app.run(debug=True)