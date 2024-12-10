from PIL import Image, ImageDraw

import math

def grayscale(img):
    return img.convert("L")

def gradient(img, *colors, direction):
    def _interpolate(start, end):
        # Compute color differences per step for gradient
        diffs = [(t - f) / lines for f, t in zip(start, end)]
        for i in range(lines):
            # Generate intermediate colors with alpha channel
            yield tuple([round(value + (diff * i)) for value, diff in zip(start, diffs)] + [255])

    draw = ImageDraw.Draw(img)

    # Calculate number of steps based on direction
    if direction == "horizontal":
        lines = img.width // (len(colors) - 1)
    elif direction == "vertical":
        lines = img.height // (len(colors) - 1)
    else:
        lines =  (img.width+img.height) // (len(colors) - 1)

    line_num = 0

    # (len(colors) - 1) = number of transitions between colors
    for i in range(len(colors) - 1):
        # Interpolate colors between pairs of colors
        for color in _interpolate(colors[i], colors[i + 1]):
            # Draw gradient lines based on direction
            if direction == "horizontal":
                draw.line([(line_num, 0), (line_num, img.height)], color, width=1)
            elif direction == "vertical":
                draw.line([(0, line_num), (img.width, line_num)], color, width=1)
            else:
                draw.line([(line_num, 0), (0, line_num)], color, width=1)
            line_num += 1

    return img

if __name__ == "__main__":
    with Image.open("./assets/isamm.png") as img:
        img = img.convert("RGBA")
        gray_img = grayscale(img)
        gray_img.save("./modified_assets/greyScale_img.jpg")
        
        colors = ((255, 0, 0), (0, 255, 0))
        grad = Image.new("RGBA", img.size, color=(0, 0, 0, 0))
        grad = gradient(grad, *colors, direction="diagonal")
        grad.putalpha(127)
        grad = Image.alpha_composite(img, grad)
        grad.save("./modified_assets/gradient_img.png")
