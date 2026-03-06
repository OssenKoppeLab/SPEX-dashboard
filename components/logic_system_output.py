from dash import html, Input, Output, dcc, State, callback, no_update


def inform_user(app) -> html:
    """
    Register the callback to update the user that new values have been entered (cluster, threshold, PET-MNI) and that recalculation of SPEX value should be performed.
    This message is displayed to prevent a situation in which the displayed values do not match the PET-MNI in the volumeslicer and the SPEX value anymore.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.
    
    Callback
    --------
    Input:
    - tracker_dict (data): Dictionary containing the threshold, cluster and filename used to calculate SPEX with.
    - session_dict (data): Dictionary containing the threshold and cluster values.
    - spex_button (n_clicks): The calculate SPEX button.
    - uploaded_pet (filename): The name of the user-read PET-MNI file.
    
    State:
    - tracker_dict (data): Dictionary containing the threshold, cluster and filename used to calculate SPEX with.

    Output:
    - alert (children): Notify the user that recalculation should be considered.

    """

    # Input is the session_dict with current stored values but also the button -> makes sure that this starts working after initial selection + button click.
    @app.callback(
        Output('alert', 'children'),
        Input('tracker_dict', 'data'),
        Input('session_dict', 'data'),
        Input('spex_button','n_clicks'),
        Input('uploaded_pet', 'filename'),
        State('tracker_dict', 'data'),
        prevent_inital_callback = True
    )

    # Give feedback on which value is not incorporated in the displayed volume_slicer / mask. Return empty if everything is similar.
    def inform_user_callback(tracker_input, selected_values, n_clicks, filename, tracker):

        if (n_clicks >= 1) & (tracker_input is not None):

            # Make sure that 'None' values are handled properly. None can be returned if the inputfields contain invalid values.
            if selected_values['threshold'] is None:
                return('Please enter a valid value threshold SUVR value and recalculate')

            if selected_values['cluster'] is None:
                return('Please enter a valid cluster-restriction in voxels and recalculate')


            # Check and notify the user that new values have been selected and the calculation button should be pressed.
            if float(tracker['threshold']) != float(selected_values['threshold']):
                return('Please re-calculate TAU-SPEX (threshold value has changed)')
            
            if int(tracker['cluster']) != int(selected_values['cluster']):
                return('Please re-calculate TAU-SPEX (cluster value has changed)')
            
            if tracker['pet_image'] != filename:
                return('Please re-calculate TAU-SPEX (input file has changed)')

        return ('')
