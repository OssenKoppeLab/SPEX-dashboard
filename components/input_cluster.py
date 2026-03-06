from dash import Dash, html
import dash_bootstrap_components as dbc


def render(app: Dash) -> html.Div:
    """
    Create the layout for an input field for the cluster value

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains an input field

    Components:
    - dd_cluster_input (dbc.Input): The input component.

    """
    
    return dbc.Col(html.Div(
        children = [

            html.Label('Select Cluster Restriction'),
            dbc.Input(placeholder = 'E.g. 50', 
                      type='number', min = 0, max = 1000,
                      value='65',
                      step = 1,  
                id = 'dd_cluster_input')

        ],
        className = "styled-numeric-input",
    ))
