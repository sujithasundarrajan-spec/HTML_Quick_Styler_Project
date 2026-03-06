def generate_css(colors):

    css = f"""
    body {{
        background:{colors[0]};
        color:white;
        font-family:Arial;
    }}

    header {{
        padding:40px;
        text-align:center;
    }}

    section {{
        padding:20px;
    }}
    """

    return css