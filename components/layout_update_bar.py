from dash import Dash, html, dcc
import dash_bootstrap_components as dbc


def render(app: Dash) -> html.Div:
    """
    Create the layout for the update_bar. The update_bar displays values that the user has selected and file that was read in.
    This bar also displays messages destined for the user originating from varies functions (such as the spex value)

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains an input field

    Components:
    - output_pet (html.Div): present the filename of the user-read PET-MNI to the user.
    - output_threshold (html.Div): present the threshold value to the user.
    - output_cluster (html.Div): present the cluster value to the user.
    - output_spex (html.Div): present the SPEX value to the user.
    - alert (html.Div): present an alert to the user.
    - output_select_new_storage_dir (html.Div): notify the user that the storage location has been updated.
    - interval_reset (dcc.Interval): Removes output_select_new_storage_dir message after some time.

    """
    
    return html.Div(
        children = [

            dbc.Row(
                [
                    # Stack for feedback on user input
                    dbc.Col(
                        dbc.Stack([
                            html.H6('User Input'),
                            html.Hr(),
                            html.Div(id = 'output_pet'),
                            html.Div(id = 'output_threshold'),
                            html.Div(id = 'output_cluster'),
                        ]),
                    ),
                    dbc.Col(
                        dbc.Stack([
                            html.H6('System Output'),
                            html.Hr(),
                            html.Div(id = 'output_spex'),
                            html.Div(id = 'alert'),

                            # Note, this id is controlled by the callback_select_new_storage_dir
                            html.Div(id = 'output_select_new_storage_dir'),
                            dcc.Interval(id="interval_reset", interval=5000, n_intervals=0, disabled=True)

                        ]),
                    ),
            ]),        
        ])