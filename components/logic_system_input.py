from dash import Dash, html, dcc, Input, Output, callback, State
import dash.dependencies as dd



def display_threshold(app: Dash) -> html.Div:
    """
    Register the callback that displays the threshold value
    This function also sets the spex_button to non-clickable if either the threshold, cluster or fileselector is empty

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------
    Input:
    - session_dict (data): Dictionary containing the threshold and cluster values.
    - uploaded_pet (contents): the actual image of the user-read PET-MNI.
    - uploaded_pet (filename): the filename of the user-read PET-MNI.

    Output:
    - spex_button (disabled): Set the button to clickable or non-clickable
    - output_threshold (children): Display field for the threshold value in the update_bar.

    """
    

# Set spex_button to non clickable if threshold, cluster or file is empty
    @app.callback(
        Output('spex_button', 'disabled'),
        [Input('session_dict', 'data'), # Threshold and cluster
        Input('uploaded_pet', 'contents')],
        [State('uploaded_pet', 'filename')] # .nii file
    )
    def clickable_button(value, contents, filename):
        threshold = value.get('threshold', 'Not Set')
        cluster = value.get('cluster', 'Not Set')

        # Turn off the button if some input information is missing
        if ((threshold is None) | (cluster is None) | (filename is None)):
            return True
        else:
            return False

# Grab values from client storage item and display
    @app.callback(
        Output('output_threshold', 'children'),
        Input('session_dict', 'data') # Open dcc.Store item
    )
    def display_stored_session(value):
        return f"Voxel threshold: {value.get('threshold', 'Not Set')}"
    

# Display cluster
def dispaly_cluster(app: Dash) -> html.Div:
    """
    Register the callback that displays the cluster value

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------      
    Input:
    - session_dict (data): Dictionary containing the threshold and cluster values.

    Output:
    - output_cluster (children): Display field for the cluster value in the update_bar.

    """

    @app.callback(
        Output('output_cluster', 'children'),
        Input('session_dict', 'data')
    )
    def display_stored_threshold(value):
        return f"Voxel cluster restriction: {value.get('cluster', 'Not Set')}"


# Display pet file name. NOT STORED IN CLIENT!
def display_pet_name(app: Dash) -> html.Div:
    """
    Register the callback that displays the filename of the user-read PET-MNI file.

    Editors note: I believe uploaded_pet content and -filename should be kept together... but I'm not sure anymore, maybe the contents value can be removed from the function.
    
    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------    
    Input:
    - uploaded_pet (contents): The actual PET-MNI Data, triggering the callback
    
    State:
    - uploaded-pet (filename): the name of the PET-MNI file.

    Output:
    - output_pet (children): Display field for the filename in the update_bar.

    """

    @app.callback(
            dd.Output('output_pet', 'children'),
            [dd.Input('uploaded_pet', 'contents')],
            [dd.State('uploaded_pet', 'filename')]
    )

    def upload_pet(contents, filename):
        if filename is None:
            return 'No PET scan has been uploaded.'
        
        if not filename.endswith('.nii'):
            return 'Please upload a .nii (Nifti) file.'
        
        # Check how many characters filename has, shorten if necessary
        display_filename = filename

        if len(display_filename) > 40:
            display_filename = display_filename[0:40] + "..."

        return f'Tau-PET MNI: {display_filename}'
    
