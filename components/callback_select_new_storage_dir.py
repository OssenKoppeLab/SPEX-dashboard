from dash import Dash, html, dcc, Input, Output, callback, State, no_update
import time
import os

from .select_storage_dir import reprompt_selector


def select_new_storage_dir(app: Dash) -> html.Div:
    """
    Register the callback that gives functionality to 'new_storage_dir_button'.

    Prompt user to select a new storage directory for storage of the user-read files and the calculated mask.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------    
    Input:
    - new_storage_dir_button (n_clicks): the select a new directory button.

    Output:
    - output_select_new_storage_dir (children): display text so the user is aware that the storage folder has been updated.
    - interval_reset (disabled): Boolean that triggers another function to remove the update message.

    """

    @app.callback(
        Output('output_select_new_storage_dir', 'children', allow_duplicate=True),
        Output('interval_reset', 'disabled', allow_duplicate=True),
        Input('new_storage_dir_button', 'n_clicks'),
        prevent_initial_call = True,
        allow_duplicate=True
    )
    def new_selection(n_clicks):

        time.sleep(1)
        
        if n_clicks > 0:

            selected = reprompt_selector()

            if selected == "":
                return 'Cancelled', False

            return 'The storage folder has been updated to: '+selected+ '.', False
        
        return no_update
    
    @app.callback(
        Output('output_select_new_storage_dir', 'children', allow_duplicate=True),
        Output('interval_reset', 'disabled', allow_duplicate=True),
        Input('interval_reset', 'n_intervals'),
        prevent_initial_call = True,
        
    )
    def reset_message(n):
        return "", True
    