from dash import Dash, html, dcc, Input, Output, callback, State, no_update
import time

from .utils import resource_path


def download_help_pdf(app: Dash) -> html.Div:
    """
    Register the callback that gives functionality to 'help_button'.

    Download the FAQ pdf file.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------   
    Input:
    - help_button (n_clicks): the download-pdf button.

    Output:
    - help_download (data): Attached download functionality.
    - help_loading (children): Activate a loading spinner animation.

    """

    @app.callback(
        Output('help_download', 'data'),
        Output('help_loading', 'children'),
        Input('help_button', 'n_clicks'),
        prevent_initial_call = True,
    )
    def download_pdf(n_clicks):

        time.sleep(1)
        
        if n_clicks > 0:
            return dcc.send_file(resource_path('init_files/FAQ_PETboard.pdf')), no_update
        
        return no_update, no_update
    