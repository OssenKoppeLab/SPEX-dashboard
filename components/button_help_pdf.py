from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc


def render(app: Dash) -> html.Div:
    """
    Create the layout for a download button (FAQ-pdf).

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains a button to download something and a spinner (a spinning element that appears when loading something).

    Components:
    - help_button (dbc.Button): Button that triggers the FAQ-pdf file download.
    - help_loading (dbc.Spinner): Spinner that triggers when the help_button is pressed.
    - help_download (dcc.Download): Give the button a download function.

    """
    
    return html.Div(
        children = [

            dbc.Button(['Quickstart Manual'],
                id = "help_button",
                n_clicks=0,
                className = 'btn btn-primary'
                ),
            html.Br(),
            dbc.Spinner(html.Div(id = 'help_loading'), show_initially=False),
            dcc.Download(id = 'help_download')
        ],
        className = 'd-grid gap-2'
    )