from PIL import Image, ImageDraw, ImageFont

def add_text(img, text, position, size, color):
    font_to_use = ImageFont.truetype("./fonts/Roboto-Regular.ttf", size)
    draw = ImageDraw.Draw(img)
    if "\n" in text:
        draw.multiline_text(position, text, font=font_to_use, fill=color)
    else:
        draw.text(position, text, font=font_to_use, fill=color)
        
    return img

if __name__ == "__main__":
    with Image.open("./assets/sidi bou said.jpg") as image:
        image = add_text(image, "Hello world !", (20, 80), 55, (255, 255, 255))
        image = add_text(image, "Good\n Morning", (50, 300), 55, (255, 255, 255))
        image.save("./modified_assets/sidi bou said with text.jpg")