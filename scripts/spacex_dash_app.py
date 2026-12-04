import os

import dash
import pandas as pd
import plotly.express as px

from dash import html
from dash import dcc
from dash.dependencies import Input, Output

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "spacex_launch_dash.csv")
spacex_df = pd.read_csv(DATA_PATH)
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

app = dash.Dash(__name__)

# Create an app layout
app.layout = html.Div(children=[html.H1('SpaceX Launch Records Dashboard',
                                        style={'textAlign': 'center', 'color': '#503D36',
                                               'font-size': 40}),
             
                                dcc.Dropdown(id='site-dropdown',  
                                            options=[{'label': 'All Sites', 'value': 'ALL'},
                                                        {'label': 'CCAFS LC-40', 'value': 'CCAFS LC-40'},
                                                        {'label': 'CCAFS SLC-40', 'value': 'CCAFS SLC-40'},
                                                        {'label': 'KSC LC-39A', 'value': 'KSC LC-39A'},
                                                        {'label': 'VAFB SLC-4E', 'value': 'VAFB SLC-4E'}],
                                            value='ALL',
                                            placeholder='Select a Launch Site here',
                                            searchable=True),
                                html.Br(),

                                html.Div(dcc.Graph(id='success-pie-chart')),
                                html.Br(),

                                html.P("Payload range (Kg):"),
                          
                                dcc.RangeSlider(id='payload-slider',
                                                min=0, max=10000, step=1000,
                                                marks={0: '0',
                                                        100: '100'},
                                                value=[min_payload, max_payload]),

                                html.Div(dcc.Graph(id='success-payload-scatter-chart')),
                                ])


@app.callback(Output(component_id='success-pie-chart', component_property='figure'),
              Input(component_id='site-dropdown', component_property='value'))
def get_pie_chart(entered_site):

    if entered_site == 'ALL':
        all_data = spacex_df.groupby('Launch Site')['class'].sum().reset_index()
        fig = px.pie(all_data, values='class', 
        names='Launch Site', 
        title='Success rate for all launch sites')
        return fig
    else:
        filtered_df = spacex_df[spacex_df['Launch Site'] == entered_site]
        site_counts = filtered_df['class'].value_counts().sort_index()
        site_counts.index = site_counts.index.map({0: 'Failure', 1: 'Success'}) 
        site_data = site_counts.reset_index()
        site_data.columns = ['Outcome', 'Count']

        fig = px.pie(site_data, values='Count', 
        names='Outcome', 
        title=f'Success rate for {entered_site} site')
        return fig


@app.callback(Output(component_id='success-payload-scatter-chart', component_property='figure'),
              [Input(component_id='site-dropdown', component_property='value'), 
              Input(component_id="payload-slider", component_property="value")])
def get_scatter_plot(entered_site, slider_range):
    low, high = slider_range
    mask = (spacex_df['Payload Mass (kg)'] > low) & (spacex_df['Payload Mass (kg)'] < high)
    if entered_site == 'ALL':
        fig = px.scatter(spacex_df[mask], x='Payload Mass (kg)', 
                        y='class', 
                        color="Booster Version Category",
                        title='Correlation between payload and success for ALL sites')
        return fig

    else:
        spacex_masked = spacex_df[mask]
        filtered_df = spacex_masked[spacex_masked['Launch Site'] == entered_site]
        fig = px.scatter(filtered_df, x='Payload Mass (kg)', 
                        y='class', 
                        color="Booster Version Category", 
                        title=f'Correlation between payload and success for {entered_site}')
        return fig

if __name__ == '__main__':
    #app.run()
    app.run_server(debug=False, host='0.0.0.0', port=8050)
