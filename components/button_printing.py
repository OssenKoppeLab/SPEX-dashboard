from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc


def render(app: Dash) -> html.Div:
    """
    Create the layout for a button to print the current window. (The logic is in assets/print_button.js)

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains a button.

    Components:
    - print_button (dbc.Button): Button that triggers the print viewer.

    """
    
    return html.Div(
        children = [

            dbc.Button(['Print TAU-SPEX overview'],
                id = "print_button",
                n_clicks=0,
                className = 'btn btn-primary'
                ),   
        ],
        className = 'd-grid gap-2'
    )