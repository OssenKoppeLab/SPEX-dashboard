import nibabel as nib
from nilearn.image import resample_to_img

from .utils import resource_path

# Resample the by the user provided image to the dimensions of the GM-mask and volumeslicer template 
def resample_to_gm_mask(pet_image):
    """
    Resample the by the user provided image to the dimensions of the GM-mask and volumeslicer template.
    Prevents situations in which:
        1: SPEX can't be calculated because the mask doesn't align. 
        2: The user-read PET-MNI can't be displayed because the PET-MNI doesnn't match the initialized dimensions of the volumeslicer

    Args: 
    - pet_image (nibabel): the user-read PET-MNI image.

    Returns:
    - pet_image (nibabel): the resampled user_read PET-MNI image to fit the gm_mask and volumeslicers used in this tool.

    """
    
    #gm_mask = nib.load('Masks GM/gm_mask_exclBG_exclHipp_Marie.nii')
    nii_image = resource_path('init_files/gm_mask_2mm.nii')
    gm_mask = nib.load(nii_image)

    # force_resample argument checks if resampling is necessary by comparing affines and shape
    pet_image = resample_to_img(source_img=pet_image, target_img=gm_mask, interpolation='continuous', copy_header=True, force_resample=False)

    return pet_image