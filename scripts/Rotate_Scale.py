from PIL import Image

def scale_by_factor(img, factor):
    """Scales the image by the given factor"""
    if factor <= 0:
        raise ValueError("Scale factor must be greater than 0!")
    return img.resize((round(img.width * factor), round(img.height * factor)))

def rotate_image(img):
    """Rotates the image by -90 degrees"""
    return img.rotate(-90, expand=True)
