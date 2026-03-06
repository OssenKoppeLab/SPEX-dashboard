import sys
import os


def resource_path(relative_path):
    """
    Navigating to files is different if the application runs as a binary vs the python terminal. 
    Ensure that the right storage location can be found in any execution context.

    Args:
    - relative_path: storage / file path 
    
    Returns:
    - relative_path (os.path): the correct path based on the execution context.
    """

    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)