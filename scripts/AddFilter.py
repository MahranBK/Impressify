from PIL import Image, ImageFilter, ImageEnhance

def darken_image(img, factor=0.5):
    """Darkens the image by the given factor"""
    enhancer = ImageEnhance.Brightness(img)
    return enhancer.enhance(factor)

def brighten_image(img, factor=1.5):
    """Brightens the image by the given factor"""
    enhancer = ImageEnhance.Brightness(img)
    return enhancer.enhance(factor)

def apply_filter(img, filter_type):
    """Applies the specified filter to the image"""
    filters = {
        "Box Blur": ImageFilter.BoxBlur(1),
        "Emboss": ImageFilter.EMBOSS,
        "Sharpen": ImageFilter.SHARPEN,
        "Smooth": ImageFilter.SMOOTH,  # Added Smooth filter
    }
    if filter_type in filters:
        return img.filter(filters[filter_type])
    else:
        raise ValueError(f"Unknown filter: {filter_type}")
