from dash import Dash, dcc, html
import dash.dependencies as dd
import dash_bootstrap_components as dbc


# Upload menu for PET MNI
def render(app: Dash) -> html.Div:
    """
    Create the layout for an upload component so the user can upload .nii and .nii.gz files to the dashboard

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.Div: a Div that contains an upload component.

    Components:
    - uploaded_pet (dcc.Upload): Upload component.

    """
    
    return html.Div(
        children=[
            # Not a bootstrap component, so bootstrap behaves strange
            dcc.Upload(
                id='uploaded_pet',
                children = html.A('Upload Tau-PET (MNI)'),
                multiple = False,
                accept='.nii, .nii.gz', # Only nifti
                className= 'btn btn-primary d-grid gap-2'
            ),
        ], 
    )


    
