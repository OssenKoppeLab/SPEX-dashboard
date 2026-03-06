from dash import Dash, html, dcc, Input, Output, callback, State, ALL, no_update, ctx
import dash_bootstrap_components as dbc
from dash_slicer import VolumeSlicer
import nibabel as nib
import nibabel.orientations as nio
import numpy as np
import os
import random
from functools import lru_cache

from .utils import resource_path
from . import select_storage_dir

# Function that prerenders an image in the same dimensions as the MNI transformation.
# Once the volumeslicer is initiated, it can be updated to display the correct MNI PET image.


def get_spex_mask():
    """
    Read the SPEX mask

    Returns:
    - spex_mask (nibabel): the SPEX mask from the user-read PET-MNI. Returns as .get_fdata() 
    """

    storage_dir = select_storage_dir.get_storage_directory()
    user_read_spex = os.path.join(storage_dir, 'user_read_spex_mask.nii')
    spex_mask = nib.load(user_read_spex).get_fdata()
    spex_mask = spex_mask.astype(np.uint8)

    return spex_mask


def render(app: Dash) -> html.Div:
    """
    Register the callback that gives functionality to the volumeslicer.

    Render the volumeslicer on the start of the application. The slicer will be initialized in a hidden Div with help of an open source ADNI image. 
    This is necessary because the slicer cannot be created once the application is running. 

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns: 
    - dbc.Container: The intial volumeslicers created at the start of the application in a hidden Div.
    
    
    Callback 1: Update the volumeslicer with a new volume
    --------
    Input:
    - display_slicer (data): Boolean variable, update the volumeslicer once the calculate SPEX function has been finished.

    Output:
    - content_window_id (children): The window in which the volumeslicers must be rendered.
    - display_slicer (data): Set the boolean back to FALSE.

    
    Callback 2: Display or remove the mask on the slicer
    --------
    Input:
    - switching_masks (value): Switch to select or deselect the mask on the slicer
    - spex_button (n_clicks): Calculate SPEX button -> for the first time the function runs

    State:
    - refresh_key (data): Refresh the first time a mask is loaded

    Output:
    - slicer_cor.overlay_data.id (data): Coronal volumeslicer
    - slicer_hor.overlay_data.id (data): Horizontal volumeslicer
    - slicer_sag.overlay_data.id (data): Sagittal volumeslicer
    - content_window_id (key): Refresh the content-window component
    - content_window_id (style): CSS styling
    - refresh_key (data): Refresh only the first time

    """


    tempfile_pet = resource_path('init_files/resampling_test.nii')
    
    if True:

        pet_mni_raw = nib.load(tempfile_pet, mmap = False)
        pet_mni = pet_mni_raw.get_fdata()
        pet_mni_affine = pet_mni_raw.affine

        orientation = nio.aff2axcodes(pet_mni_affine)

        if (orientation[0] == 'L'):
            orientation_text = 'L - R'
        else:
            orientation_text = 'R - L'

        # Set image in original orientation 
        pet_mni = np.rot90(pet_mni, 1, axes= (0,2))
        pet_mni = np.flip(pet_mni, axis = 1)
        pet_mni = np.flip(pet_mni, axis = 2)

        # Coronal plane
        slicer_cor = VolumeSlicer(app, pet_mni, axis = 1, scene_id = 'card_pet', thumbnail = False)
        slicer_cor.graph.config['scrollZoom'] = False

        # Slicer_cor.graph.figure for plotly figure methods and attributes
        slicer_cor.graph.figure.update_layout(plot_bgcolor = '#FFFFFF')
        slicer_cor.graph.figure.update_traces(renderer = 'webgl')

        # Slicer.Slider for accessing dcc.slider attributes
        slicer_cor.slider.marks = None

        cor_card = dbc.Card(
            [
                dbc.CardHeader("Coronal view"), 
                dbc.CardBody(
                    [
                        html.Div(orientation_text, className="text-muted small p-0 left-right-text"),
                        slicer_cor.graph,
                        slicer_cor.slider,
                        *slicer_cor.stores,
                    ],
                    class_name="p-1 pb-0"  # Remove padding, center content
                ),
            ],
            class_name="card border-primary mb-3 card_printing"
        )


        # Horizontal plane
        slicer_hor = VolumeSlicer(app, pet_mni, axis = 0, scene_id = 'card_pet', thumbnail = False)
        slicer_hor.graph.config['scrollZoom'] = False
        slicer_hor.graph.figure.update_layout(plot_bgcolor = '#FFFFFF')
        slicer_hor.slider.marks = None

        hor_card = dbc.Card(
            [
                dbc.CardHeader("Horizontal view"), 
                dbc.CardBody(
                    [
                        html.Div(orientation_text, className="text-muted small p-0 left-right-text"),
                        slicer_hor.graph,
                        slicer_hor.slider,
                        *slicer_hor.stores,
                    ],
                    class_name="p-1 pb-0"  # Remove padding, center content
                ),
            ],
            class_name="card border-primary mb-3 card_printing"
        )


        # Sagittal plane
        slicer_sag = VolumeSlicer(app, pet_mni, axis = 2, scene_id = 'card_pet', thumbnail = False)
        slicer_sag.graph.config['scrollZoom'] = False
        slicer_sag.graph.figure.update_layout(plot_bgcolor = '#FFFFFF')
        slicer_sag.slider.marks = None

        sag_card = dbc.Card(
            [
                dbc.CardHeader("Sagittal view"), 
                dbc.CardBody(
                    [
                        html.Div(className="text-muted small p-0 left-right-text"),
                        slicer_sag.graph,
                        slicer_sag.slider,
                        *slicer_sag.stores,
                    ],
                    class_name="p-1 pb-0"  # Remove padding, center content
                ),
            ],
            class_name="card border-primary mb-3 card_printing"
        )


        ### Change the volume to be displayed but only display once the calculate SPEX and SPEX mask creation function has confirmed that the volume is ready to be displayed.
        @app.callback(
            Output('content_window_id', 'children'),
            Output('display_slicer', 'data', allow_duplicate=True),
            Input('display_slicer', 'data'), # This is a boolean variable
            prevent_initial_call = True
        ) 

        # This function fires as soon as the display_slicer is set to True from the 'calculation' function.
        def change_volume(display_slicer):

            print(display_slicer)
            
            if display_slicer:

                storage_dir = select_storage_dir.get_storage_directory()
                user_read_mni = os.path.join(storage_dir, 'user_read_pet_mni.nii')
                vol = nib.load(user_read_mni, mmap = False)
                vol = vol.get_fdata()

                vol = np.rot90(vol, 1, axes= (0,2))
                vol = np.flip(vol, axis = 1)
                vol = np.flip(vol, axis = 2)

                # Update the slicer views
                slicer_cor._update_volume(vol, False)
                slicer_hor._update_volume(vol, False)
                slicer_sag._update_volume(vol, False)

                return dbc.Container(
                    [
                    dbc.Spinner(html.Div(id='loading1')),
                    dbc.Checklist(
                        options=[
                            {"label": "TAU-SPEX Mask", "value": True},
                        ],
                        # NOTE: set to TRUE so the container updates with new key immediately upon volume + mask change
                        # Otherwise, very plausible that one of the slicer views displays frozen
                        value=[True],
                        id='switching_masks',
                        inline=True,
                        switch=True,
                    ),
                    dbc.Row([dbc.Col(cor_card, width = 4),
                                dbc.Col(hor_card, width = 4), 
                                dbc.Col(sag_card, width = 4)
                                ])
                    ],
                    fluid=True
                    ), False
            
            # Return nothing if the calculations are not finished yet.
            return no_update, False


        # Load an unload mask with switch button
        # volume_window is refreshed only when the mask is loaded for the first time
        # refresh_key = True if a mask has been generated. Refresh_key = False after the spex-button has been pressed
        # NOTE: This callback is responsible for displaying the updated volume! (otherwise the volume won't load correctly)
        @app.callback(
            [
                Output(slicer_cor.overlay_data.id, "data"),
                Output(slicer_hor.overlay_data.id, "data"),
                Output(slicer_sag.overlay_data.id, "data"),
                Output('content_window_id', 'key'),
                Output('content_window_id', 'style'),
                Output('refresh_key', 'data')
            ],
            Input("switching_masks", "value"),
            Input('spex_button', 'n_clicks'),
            State('refresh_key', 'data'),
            prevent_initial_call = True
        )
        def apply_mask(switch_value, calculate_button, has_key_been_set):

            # Catch the triggers so can make destiction between switch values and button presses
            triggered = ctx.triggered_id

            if not switch_value:
                mask_cor = slicer_cor.create_overlay_data(None, None)
                mask_hor = slicer_hor.create_overlay_data(None, None)
                mask_sag = slicer_sag.create_overlay_data(None, None)
                return mask_cor, mask_hor, mask_sag, no_update, no_update, no_update
            
            # Set refresh_key to False so refresh will take place after pressing spex_button and volumes will load correctly
            if triggered == 'spex_button':
                return no_update, no_update, no_update, no_update, no_update, False

            # Load SPEX mask each time the button is pressed to ensure latest mask is used
            spex_mask = get_spex_mask()

            spex_mask = np.rot90(spex_mask, 1, axes = (0,2))
            spex_mask = np.flip(spex_mask, axis = 1)
            spex_mask = np.flip(spex_mask, axis = 2)

            mask_cor = slicer_cor.create_overlay_data(spex_mask, '#D21F3C')
            mask_hor = slicer_hor.create_overlay_data(spex_mask, '#D21F3C')
            mask_sag = slicer_sag.create_overlay_data(spex_mask, '#D21F3C')

            # Only refresh the key once when the spex_button has been pressed
            if not has_key_been_set:

                new_key = str(random.randint(0, 1000))
                
                return mask_cor, mask_hor, mask_sag, new_key, {"display": "block"}, True   

            return mask_cor, mask_hor, mask_sag, no_update, no_update, has_key_been_set


        # Return this to a hidden Div so everything is loaded upon the start of the application
        # Required to make sure the VolumeSlicer updates work correctly!
        return dbc.Container(
            [
            dbc.Spinner(html.Div(id='loading1')),
            dbc.Checklist(
                options=[
                    {"label": "TAU-SPEX Mask", "value": False},
                ],
                value=[],
                id='switching_masks',
                inline=True,
                switch=True,
            ),
            dbc.Row([dbc.Col(cor_card, width = 4),
                        dbc.Col(hor_card, width = 4), 
                        dbc.Col(sag_card, width = 4)])
            ],
            fluid=True
            )    

        
    