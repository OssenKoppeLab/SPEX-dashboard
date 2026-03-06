from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc

# Create a button that functions to calculate spex and the spex mask
def render(app: Dash) -> html.Div:
    """
    Create the layout for a button that calculates Tau-SPEX

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains a button.

    Components:
    - spex_button (dbc.Button): Button to calculate Tau-SPEX.

    """
    
    return html.Div(
        children = [

            dbc.Button(['Calculate Tau-SPEX'],
                    id = "spex_button",
                    n_clicks=0,
                    className = 'btn btn-primary',
            ),
            dbc.Spinner(html.Div(id = 'loading'), show_initially=False),
            
        ],
        className = 'd-grid gap-2'
    )
    