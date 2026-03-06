import nibabel as nib
import numpy as np
from skimage.measure import label
from dash import Input, Output, State, callback, no_update
import os
from functools import lru_cache
import time

from . import select_storage_dir
from .utils import resource_path

def calculate_spex(threshold, restriction, masked_pet):
    """
    Function to calculate spatial extent in a region of interest.
    This function also takes into account a cluster restriction, meaning that only voxels in clusters > restriction value are included in the SPEX calculation.

    Args: 
    - threshold (number): SUVR threshold for voxels to be counted towards the spatial extent.
    - masked_pet (nibabel): Masked image comprised of PET image + GM-mask of interest.
    - restriction (number): Total amount of voxels that need to be clustered to be taken into account for SPEX.

    Returns
    - voxel_count_mask: total voxels in the mask.
    - spatial_extent: the spatial extent in the given masked_pet image.

    """
    # Extract total amount of voxels in the masked pet image that are non zero
    voxel_count_mask = np.count_nonzero(masked_pet)

    # Extract SUVR positive voxels in the masked image
    masked_pet_threshold = masked_pet >= threshold

    # Create the connected voxel clusters
    clustered_pet = label(masked_pet_threshold)
    cluster_size = np.bincount(clustered_pet.ravel())

    # Select the labels of the clusters with >= restriction voxels
    valid_clusters = np.where(cluster_size >= restriction)[0]

    # Cluster 0 is comprised of background information, remove this from the list of valid clusters or all zeros will be converted to 1
    valid_clusters = valid_clusters[1:]

    # Boolean array with 1 representing a cluster in the valid cluster list
    final_pet = np.isin(clustered_pet, valid_clusters).astype(int)
    
    # Count the SUVR positive voxels after cluster restriction
    positive_voxels_count_mask = np.count_nonzero(final_pet)

    # Spatial extent is calculated by the amount of positive voxels / total voxels
    spatial_extent = positive_voxels_count_mask / voxel_count_mask * 100

    return(voxel_count_mask, spatial_extent, final_pet)



@lru_cache(maxsize=1)
def get_gm_mask():
    """
    Read the gray_matter (gm)-mask and store this mask in cache to speed up the calculation process.

    Returns
    - nibabel voxel data: gm_mask.get_fdata()

    """

    path = resource_path('init_files/gm_mask_2mm.nii')
    return nib.load(path, mmap = False).get_fdata()


def calculate_spex_user_pet(threshold_value, cluster_restriction):
    """
    Calculate spex from the user read PET-MNI image AND create a SPEX mask that can later be overlayed on the user read PET-MNI image.

    Args: 
    - threshold_value (number): SUVR threshold for voxels to be counted towards the spatial extent.
    - cluster_restriction (number): Total amount of voxels that need to be clustered to be taken into account for SPEX.

    Returns
    - spex: percentage of spatial extent in the brain.

    """

    # Set path to pet_mni
    filename = 'user_read_pet_mni.nii'
    storage_dir = select_storage_dir.get_storage_directory()
    file_path = os.path.join(storage_dir, filename)
    
    # Read in the pet_mni
    try:
        pet_mni = nib.load(file_path, mmap=False)
    except FileNotFoundError:
        message = "An error has occured, did you accidentally remove the PET-MNI file?"
        return message
    except Exception as e:
        message = (f"An unexpected error occurred: {e}")
        return message
    
    # Get data and calculate SPEX
    pet_mni_data = pet_mni.get_fdata()
    gm_mask_data = get_gm_mask()

    masked_pet = pet_mni_data * gm_mask_data
    voxel_count, spex, final_pet_mask = calculate_spex(threshold_value, cluster_restriction, masked_pet)
    spex = round(spex , 2)

    # Store the returned mask that contains the SPEX voxels, storing is necessary to ensure the mask can be loaded and unloaded in the volumeslicer
    spex_mask = nib.Nifti1Image(final_pet_mask, affine=pet_mni.affine, header=pet_mni.header)
    filename = "user_read_spex_mask.nii"
    storage_dir = select_storage_dir.get_storage_directory()
    file_path = os.path.join(storage_dir, filename)

    nib.save(spex_mask, file_path)

    return spex


def calculate_display_spex(app):
    """
    Register the callback that computes and displays the SPEX value.

    This function attatches a Dash callback to the provided application instance.txt.

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.
    
    Callback
    --------
    Input:
    - spex_button (n_clicks): the calculate spex button.
    
    Data:
    - session_dict (data): dictionary containing threshold and cluster values.
    - Uploaded_pet (filename): contain the user-read PET-MNI filename.

    Output:
    - download_button (disabled): Alter the download_button to be clickable after SPEX has been calculated.
    - display_slicer (data): Boolean variable that is set to 'TRUE' when SPEX has been calculated.
    - loading (children): Activate a loading spinner animation.
    - output_spex (children): Display the SPEX value after SPEX has been calculated.
    - tracker_dict (data): Keep track of the cluster and threshold values AND the PET-MNI filename to prompt the user again if input values have been altered.
    - loading_content_window (children): To no purpose anymore.

    """

    # set SPEX value in dcc.Store dict
    # Update download_button to be clickable after calculation has been finished
    # Update display_slicer dcc.Store item to True -> True means fire update_volume function
    @app.callback(
        Output('download_button', 'disabled'),
        Output('display_slicer', 'data'),
        Output('loading', 'children'),
        Output('output_spex', 'children'),
        Output('tracker_dict', 'data'),
        Output('loading_content_window', 'children'),
        Input('spex_button','n_clicks'),
        State('session_dict', 'data'),
        State('uploaded_pet', 'filename'),
        running=[(Output("spex_button", "disabled"), True, False)],
        prevent_initial_call = True,
        )

    def threshold_value_selection(n_clicks, stored_data, filename):

        # Make sure it doesn't fire on 0 clicks because no PET-MNI has been selected yet
        if n_clicks >= 1:

            # Build-in check to prevent calculation execution if someone presses the button before it gets inactive
            if (stored_data['threshold'] is not None) | (stored_data['cluster'] is not None):

                # Calculate with the user provided threshold and cluster value
                spex = calculate_spex_user_pet(float(stored_data['threshold']), int(stored_data['cluster']))
                
                # Check if spex contains a string (indicating error) or a numerical value indicating succesful calculation
                if isinstance(spex, str):
                    output_string = spex

                else:
                    output_string = f'TAU-SPEX: {spex}%'

                # Keep track of the used values for this calculation (for logic_system_output)
                tracker_dict = {}

                tracker_dict['threshold'] = stored_data['threshold']
                tracker_dict['cluster'] = stored_data['cluster']
                tracker_dict['pet_image'] = filename

                return False, True, no_update, output_string, tracker_dict, no_update
            
        # Return nothing when it's not the first button press
        return False, False, no_update, no_update, no_update, no_update
    


