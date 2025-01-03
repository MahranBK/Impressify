from PIL import Image, ImageDraw

def grayscale(img):
    """Converts the image to grayscale."""
    return img.convert("L")

def gradient(img, *colors, direction="horizontal"):
    """Applies a gradient overlay to the image."""
    def _interpolate(start, end, steps):
        diffs = [(t - f) / steps for f, t in zip(start, end)]
        for i in range(steps):
            yield tuple([round(value + (diff * i)) for value, diff in zip(start, diffs)] + [255])

    draw = ImageDraw.Draw(img)

    if direction == "horizontal":
        steps = img.width // (len(colors) - 1)
    elif direction == "vertical":
        steps = img.height // (len(colors) - 1)
    else:
        steps = (img.width + img.height) // (len(colors) - 1)

    line_num = 0
    for i in range(len(colors) - 1):
        for color in _interpolate(colors[i], colors[i + 1], steps):
            if direction == "horizontal":
                draw.line([(line_num, 0), (line_num, img.height)], color, width=1)
            elif direction == "vertical":
                draw.line([(0, line_num), (img.width, line_num)], color, width=1)
            else:
                draw.line([(line_num, 0), (0, line_num)], color, width=1)
            line_num += 1

    return img
