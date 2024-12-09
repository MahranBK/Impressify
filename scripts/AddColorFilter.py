import random

from PIL import Image, ImageDraw

def grayscale(img):
    return img.convert("L")

if __name__ == "__main__":
    with Image.open("./assets/flowers.jpg") as img:
        img = img.convert("RGBA") # rgb with Alpha channel (opacity)
        gray_img = grayscale(img)
        gray_img.save("./modified_assets/greyScale flowers.jpg")
