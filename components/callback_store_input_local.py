from dash import Dash, html, dcc, Input, Output, callback, State


def store(app: Dash) -> html.Div:

    """
    Register the callback that stores the threshold and cluster value in a dcc.Store (global) dictionary.

    Store user input to be accessable from other functions.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------        
    Input:
    - dd_threshold_input (value): the threshold value
    - dd_cluster_input (value): the cluster value

    State:
    - session_dict (data): the dictionary to be updated.

    Output:
    - session_dict (data): Update the dictionary to store the new values.

    """

    # Retrieve the value from dropdown and store in dcc.Store dict
    @app.callback(
        Output('session_dict', 'data'), # Store in dcc.Store item
        Input('dd_threshold_input','value'),
        Input('dd_cluster_input', 'value'),
        State('session_dict', 'data') # Get the current state of dcc.Store
        )
    def threshold_value_selection(threshold_value, cluster_value, stored_data):

        if stored_data is None:
            stored_data = {}
        stored_data['threshold'] = threshold_value
        stored_data['cluster'] = cluster_value

        return stored_data

    
    