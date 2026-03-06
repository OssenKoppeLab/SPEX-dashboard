from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc


def render(app: Dash) -> html.Div:
    """
    Create the layout for a button that changes the temporary storage location

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains a button.

    Components:
    - new_storage_dir_button (dbc.Button): Button to alter the storage location.

    """
    
    return html.Div(
        children = [

            dbc.Button(['Change storage location'],
                id = 'new_storage_dir_button',
                n_clicks=0,
                className = 'btn btn-primary'
                ),   
        ],
        className = 'd-grid gap-2'
    )