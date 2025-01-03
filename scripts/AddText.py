from PIL import Image, ImageDraw, ImageFont
import textwrap

def add_text(img, text, position, size, color):
    """Adds text to the image."""
    font_to_use = ImageFont.truetype("./fonts/Roboto-Regular.ttf", size)
    draw = ImageDraw.Draw(img)

    max_width = img.width - position[0]
    char_width = font_to_use.getbbox('A')[2] - font_to_use.getbbox('A')[0]

    wrapped_text = textwrap.fill(text, width=max_width // char_width)
    draw.text(position, wrapped_text, font=font_to_use, fill=color)

    return img
