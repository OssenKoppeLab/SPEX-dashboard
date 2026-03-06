from dash import Dash, html, dcc, Input, Output, callback, State, no_update
import time
import os

from . import select_storage_dir


def download_mni_pet(app: Dash) -> html.Div:
    """
    Register the callback that gives functionality to 'download_button'.

    Download the transformed user-read PET-MNI file.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------     
    Input:
    - download_button (n_clicks): the download-PET-MNI button.

    Output:
    - download_content (data): Attached download functionality.
    - download_loading (children): Activate a loading spinner animation.

    """

    @app.callback(
        Output('download_content', 'data'),
        Output('download_loading', 'children'),
        Input('download_button', 'n_clicks'),
        prevent_initial_call = True,
    )
    def download(n_clicks):

        time.sleep(1)
        
        if n_clicks > 0:

            filename = 'user_read_pet_mni.nii'
            storage_dir = select_storage_dir.get_storage_directory()
            file_path = os.path.join(storage_dir, filename)
            
            return dcc.send_file(file_path), no_update
        
        return no_update, no_update
