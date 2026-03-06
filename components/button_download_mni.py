from dash import Dash, html, dcc, Input, Output, callback 
import dash_bootstrap_components as dbc


def render(app: Dash) -> html.Div:
    """
    Create the layout for a download button (transformed PET-MNI file).

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains a button to download something and a spinner (a spinning element that appears when loading something).

    Components:
    - download_button (dbc.Button): Button that triggers the transformed PET-MNI file download.
    - download_loading (dbc.Spinner): Spinner that triggers when the download_button button is pressed.
    - download_content (dcc.Download): Give the button a download function.

    """

    return html.Div(
        children = [

            dbc.Button(['Download resampled PET in MNI space'],
                id = "download_button",
                n_clicks=0,
                className = 'btn btn-primary',
                disabled=True,
                ),   
            dbc.Spinner(html.Div(id = 'download_loading'), show_initially=False),
            dcc.Download(id = 'download_content')
        ],
        className = 'd-grid gap-2'
    )
