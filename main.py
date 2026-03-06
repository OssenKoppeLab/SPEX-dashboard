import dash
import dash_bootstrap_components as dbc
from components.layout import create_layout
from components.select_storage_dir import *
import sys

external_stylesheets = [dbc.themes.PULSE]

# Set storage loction first for temporary storage of the user read MNI image
get_storage_directory()

def main() -> None:

    app = dash.Dash(external_stylesheets = external_stylesheets)
    app.title = "PET-board"

    # Everything in layout is executed only ONCE, only callbacks can be used to make functions dynamic!
    app.layout = create_layout(app)

    # NOTE, set debug=Off when the application is finalized.
    app.run(debug=False, use_reloader=False)

if __name__ == "__main__":
    main()

    