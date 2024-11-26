from PIL import Image, ImageDraw

def draw_cross(img, color):
    width, height = img.size
    draw = ImageDraw.Draw(img)
    draw.line((0, 0, width, height), fill=color, width=5)
    draw.line((0, height, width, 0), fill=color, width=5)
    return img

def draw_rectangle(img, topLeft, bottomRight, color):
    draw = ImageDraw.Draw(img)
    draw.rectangle((topLeft, bottomRight), fill=color)
    return img

def draw_square(img, topLeft, size, color):
    draw = ImageDraw.Draw(img)
    draw.rectangle((topLeft, (topLeft[0] + size, topLeft[1] + size)), fill=color)
    return img

def draw_ellipse(img, topLeft, bottomRight, color):
    draw = ImageDraw.Draw(img)
    draw.ellipse((topLeft, bottomRight), fill=color)
    return img

def draw_circle(img, position, radius, color):
    draw = ImageDraw.Draw(img)
    draw.circle((position), radius, fill=color)
    return img

if __name__ == "__main__":
    with Image.open("./assets/tiger.jpg") as image:
        image_crossed = draw_cross(image, (0, 0, 0))
        image_crossed.save("./modified_assets/tiger_crossed.jpg")
        image_rectangle = draw_rectangle(image, (30,30), (300,120),(0, 0, 0))
        image_rectangle.save("./modified_assets/tiger_rectangle.jpg")
        image_square = draw_square(image, (200,279), 200, (0, 0 ,0))
        image_square.save("./modified_assets/tiger_square.jpg")
        image_circle = draw_circle(image, (400,279), 50, (0, 0 ,255))
        image_circle.save("./modified_assets/tiger_circle.jpg")       
        image_ellipse = draw_ellipse(image, (100,30), (350,120),(0, 255, 0))
        image_ellipse.save("./modified_assets/tiger_ellipse.jpg")
