from dash import Dash, html

# Current version of the application, to be displayed for the user
def render(app: Dash) -> html.Div:
    """
    Create the layout for a version number

    Args: 
    - app (dash.Dash): Dash application instance to which all layout and callback functions will be attached.

    Returns:
    - html.P: a paragraph that contains the version number.

    """
    
    return html.Div(
        children = [

            html.P(['Version: 1.0 (Beta)']),
        ]
    )