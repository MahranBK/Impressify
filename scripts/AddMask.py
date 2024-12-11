from PIL import Image, ImageDraw, ImageOps

def crop_center_circle(image):
    offset = (image.width - image.height) // 2
    image = image.crop((offset, 0, image.height + offset, image.height))
    
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse(((0, 0), image.size), fill=255)

    # adjust image size to mask size by cropping the image according to the centering parameter
    out = ImageOps.fit(image, mask.size, centering=(0.5, 0.5)) 
    
    # add the mask as alpha(transparency) layer to the image, the black filled area becomes transparent & white area shows what's left of the image
    out.putalpha(mask)
    
    return out

def round_edges(img, radius):
    # ensure radius is not > than half the dimensions of the image so the mask fits well within the dimensions of the image
    radius = min(radius, img.width // 2, img.height // 2)

    # create a black mask & draw a white circle on it
    mask = Image.new("L", (radius * 2, radius * 2), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, radius*2, radius*2), fill=255)

    # create white canvas 
    alphaMask = Image.new("L", img.size, 255)

    """
    - paste (topLeft,bottomLeft,topRight,bottomRight) edges of the mask on alphaMask 
    - crop takes (left,top,right,bottom) tuple then crops a rectangle with coordinates (left,top) pixel & (right,bottom) pixel
    - box determines where to paste the cropped part of mask
    """
    alphaMask.paste(mask.crop((0, 0, radius, radius)), box=(0, 0))
    alphaMask.paste(mask.crop((0, radius, radius, radius*2)), box=(0, img.height - radius))
    alphaMask.paste(mask.crop((radius, 0, radius*2, radius)), box=(img.width - radius, 0))
    alphaMask.paste(mask.crop((radius, radius, radius*2, radius*2)), box=(img.width - radius, img.height - radius))

    # add alphaMask as alpha(transparency) layer to the image, the black filled area becomes transparent & white area shows what's left of the image
    img.putalpha(alphaMask)

    return img

if __name__ == "__main__":
    with Image.open("./assets/Ford Mustang 1969.jpg") as image:
        image = image.convert("RGBA")
        circularImage = crop_center_circle(image)
        circularImage.save("./modified_assets/circular cropped Ford Mustang 1969.png")

        rounded_img = round_edges(image, 700)
        rounded_img.save("./modified_assets/round edges Ford Mustang 1969.png")
