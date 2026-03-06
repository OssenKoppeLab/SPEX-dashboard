from dash import Dash, html
import dash_bootstrap_components as dbc


def render(app: Dash) -> dbc.Col:
    """
    Create the layout for an input field for the threshold value

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains an input field

    Components:
    - dd_threshold_input (dbc.Input): The input component.

    """

    return dbc.Col(html.Div(
        children = [

            html.Label('Select Threshold'),
            dbc.Input(placeholder = 'E.g. 1.50',
                      type='number', min = 0.1, max = 5.0, step = 0.01,
                      value='1.65',
                      id = 'dd_threshold_input')

        ],
        className = "styled-numeric-input",
    ),
    width = 12)
