# HTML layout 

from dash import Dash, html, dcc, Input, Output, callback 
import dash_bootstrap_components as dbc

from . import input_threshold
from . import input_cluster
from . import button_download_mni
from . import button_spex_and_mask_calculation
from . import button_printing
from . import button_help_pdf
from . import callback_button_download
from . import callback_button_help_pdf
from . import callback_store_input_local
from . import logic_system_input
from . import layout_update_bar
from . import button_read_pet_mni
from . import callback_button_read_write_pet_mni
from . import calculation 
from . import update_content_window
from . import logic_system_output
from . import version_display
from . import button_select_new_storage_dir
from . import callback_select_new_storage_dir


def create_layout (app: Dash) -> html.Div:
    """
    Create the layout for the entire application.
    This function combines render functions originating from other files.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - dbc.Container: The entire layout of the application.

    Components:
    - session_dict (dcc.Store): Dictionary for threshold, cluster and spex value.
    - display_slicer (dcc.Store): Boolean used to notify the application that the PET-MNI can be displayed in the volumeslicers as soon as the SPEX calculations and -mask are finished.
    - refresh_key (dcc.Store): Boolean to keep track if the volumeslicer has been refreshed with a new key (reload the html background).
    - tracker_dict (dcc.Store): Dictionary to keep track of the values used for a SPEX calculation. Can be used to prompt the user to press recalculate.

    - content_window_id (html.Div): The html element for the volumeslicers.
    - dummy (html.Div): a hidden Div
    """
        
    return dbc.Container([

        # Store data in the client that can be accessed later on.
        dcc.Store(id='session_dict', data = {'threshold': None, 
                                                'cluster': None,
                                                'spex': None,
                                                }),
        
        # Client store for displaying volume_slicer after the calculating SPEX function.
        dcc.Store(id = 'display_slicer', data = False),

        # New volume has been read.
        #dcc.Store(id = 'new_volume_read', data = False),

        # Keep track if the volume_slicer display window has been refreshed with a new key.
        dcc.Store(id = 'refresh_key', data = False),

        # Store the values used to be able to prompt the user to re-calculate.
        dcc.Store(id ='tracker_dict', data = {'threshold': None,
                                                'cluster' : None,
                                                'pet_image': None,
                                            }),

        ### Layout of the application

        dbc.Row([

            # Navigation bar
            dbc.Col([

                dbc.Stack([

                    html.H2('PET-Board'),

                    html.Hr(),
                    
                    # Render dropdown for threshold
                    input_threshold.render(app),

                    # Render dropdown for cluster restriction
                    input_cluster.render(app),

                    # Render PET MNI read in menu
                    button_read_pet_mni.render(app),

                    html.Hr(),

                    # Render button for calculation SPEX
                    button_spex_and_mask_calculation.render(app),

                    html.Hr(),

                    # Render the download button
                    button_download_mni.render(app),
                    callback_button_download.download_mni_pet(app),

                    # Render the print button (logic in /assets/print_button)
                    button_printing.render(app),

                    # Render the select a new storage dir button
                    button_select_new_storage_dir.render(app),
                    callback_select_new_storage_dir.select_new_storage_dir(app),

                    # Render the FAQ download button
                    button_help_pdf.render(app),
                    callback_button_help_pdf.download_help_pdf(app),

                    # Add in the current version of the application
                    version_display.render(app),

                ], gap = 3),

                # Load in callbacks for dropdowns
                callback_store_input_local.store(app),

            ], className='navigation_bar no_print', width = 2),

            dbc.Col([

                # Update bar
                dbc.Row([

                    dbc.Col([
    
                        # Render output frame to display the input values
                        layout_update_bar.render(app),

                        # Add functionality
                        logic_system_input.display_threshold(app),
                        logic_system_input.dispaly_cluster(app),
                        logic_system_input.display_pet_name(app),

                        # Update user on unapplied changes
                        logic_system_output.inform_user(app),
                    ]),
                ]),

                html.Hr(),

                # Updater Window (main content)
                dbc.Row([

                    dbc.Col([

                        # Spinner so users is updated when the program is loading the volumeslicer
                        dbc.Spinner(html.Div(id = 'loading_content_window')),

                        # Need the div to hide content
                        html.Div(id = 'content_window_id', style={"display": "none"}, children=[

                            calculation.calculate_display_spex(app),
                            
                            #output_window_pet_mni.render(app),
                            update_content_window.render(app),

                            # Store the MNI file
                            callback_button_read_write_pet_mni.read_write_image(app),

                        ], className = 'content_window'),

                    ]),
                ]),
            
            ]) # End column right-side of application
        ]), # End row

        html.Div(id = "dummy", style = {"display": "none"}),
        
    ], 
        fluid=True,
        className='main_container') # closing Container
