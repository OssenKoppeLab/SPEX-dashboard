from dash import Dash, dcc, html, Input, Output, callback, State
import nibabel as nib
import base64
import io
from nibabel import FileHolder, Nifti1Image
import os

from . import select_storage_dir
from . import resample


# Store the path for PET_MNI, the filename is accessable via State

def read_write_image(app: Dash) -> html.Div:
    """
    Register the callback that writes the user_read PET-MNI file

    Once the .nii file has been selected, the file has to be written to a predetermined storage location.
    Since dash can't intuitively filepaths. We decided on writing the image to a storage location that is known by the application. Doing so enables us to access it in any callback.
    
    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Callback
    --------    
    Input:
    - uploaded_pet (contents): The file data. Callback fires as soon as a file has been selected.

    State:
    - uploaded_pet (filename): The filename. (The image is borken down in a content and filename component)

    """

    @app.callback(
        Input('uploaded_pet', 'contents'),
        State('uploaded_pet', 'filename'),
    )

    def write_temp_pet_file(contents, filename):
        if contents is None:
                return 'No Tau-PET MNI has been uploaded.'
                
        # File comes in as base64 string to be transfered over HTTP
        content_type, content_string = contents.split(',')
    
        # Convert this base64string into binary data that represents the nifti file
        decoded = base64.b64decode(content_string)

        # BytesIO turns 'decoded' into a memory stored file -> which is done in bytes
        pet_temp = io.BytesIO(decoded)

        # Fileobj needs an BytesIO object from memory. FileHolder is a class for filenames
        # The way to read in a nifti as nibabel object from bytestreams
        fh = FileHolder(fileobj = pet_temp)
        pet_mni = Nifti1Image.from_file_map({'header': fh, 'image': fh})

        # Resample PET image to fit volumeslicer display and GM-mask for SPEX calculation
        resampled_pet_mni = resample.resample_to_gm_mask(pet_mni)

        # Store file for later access in the directory from config.json
        filename = 'user_read_pet_mni.nii'
        storage_dir = select_storage_dir.get_storage_directory()
        file_path = os.path.join(storage_dir, filename)

        nib.save(resampled_pet_mni, file_path)


        

        
        

    