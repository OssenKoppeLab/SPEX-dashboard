import os
import json
import tkinter as tk
from tkinter import Tk, filedialog, messagebox

# Function to promp user to select a working directory to temporary store .nii files for viewing and SPEX calculations
def get_storage_directory():
    """
    NOTE: FUNCTION ONLY WORKS ON WINDOWS

    Create a folder in %appdata% that contains a config.json file. This file contains the full path to the storage location for the user-read PET-MNI and SPEX-mask.
    This storage is necessary to ensure data is accessable for multiple callback functions.

    Function ultilizes tk_inter, enabling the user to navigate through the windows file-explorer and select an appropriate storage location.

    Returns:
    - config[work_dir] (dict): The selected storage location.

    """

    # Make folder in appdata to store config.json file, if the folder doesn't excist already
    base_dir = os.path.join(os.environ['APPDATA'], "PET-board")
    os.makedirs(base_dir, exist_ok=True)

    config_file=os.path.join(base_dir, "config.json")

    # Check if config.json exists
    if os.path.exists(config_file):
        try:
            with open(config_file) as f:
                config = json.load(f)
            if "work_dir" not in config or not config["work_dir"]:
                raise ValueError
        except (json.JSONDecodeError, ValueError):
            config = None
    else:
        config = None

    if config is None:
        # Create a single hidden Tk root
        root = tk.Tk()
        root.withdraw()

        # Force to the front so it's easy to find
        root.attributes('-topmost', True)
        root.update()

        # Show info dialog
        messagebox.showinfo(
            "Welcome",
            "PET-board start-up.\n"
            "Please select a working directory where patient files will be temporary stored.\n\n"
            "This folder will be used for all file uploads and remembered for future runs.\n"
            "Press 'OK' to continue."
        )

        # Folder selection dialog
        work_dir = filedialog.askdirectory(title="Select working directory for patient files")

        # Destroy the Tk instance after dialogs
        root.destroy()

        if not work_dir:
            print("Please select a directory where you want to temporary store the images used in this application. The application won't boot otherwise")
            raise RuntimeError("No working directory selected. Exiting.")

        config = {"work_dir": work_dir}
        with open(config_file, "w") as f:
            json.dump(config, f)

    return config["work_dir"]

# Prompt again to select a directory
def reprompt_selector():
    """
    NOTE: FUNCTION ONLY WORKS ON WINDOWS

    Reprompt the user to change the storage location.

    Function ultilizes tk_inter, enabling the user to navigate through the windows file-explorer and select an appropriate storage location.

    Returns:
    - work_dir: indicating if a new dir has been selected or if the prompt has been cancelled.

    """

    # Make folder in appdata to store config.json file, if the folder doesn't excist already
    base_dir = os.path.join(os.environ['APPDATA'], "PET-board")
    config_file=os.path.join(base_dir, "config.json")

    root = tk.Tk()
    root.withdraw()

    # Force to the front so it's easy to find
    root.attributes('-topmost', True)
    root.update()

    # Folder selection dialog
    work_dir = filedialog.askdirectory(title="Select working directory for patient files")

    # Destroy the Tk instance after dialogs
    root.destroy()

    # Could be that the user cancels the prompt: dont alter the file
    if not work_dir:
        print('annuleren')
        return work_dir

    config = {"work_dir": work_dir}
    with open(config_file, "w") as f:
        json.dump(config, f)

    return work_dir