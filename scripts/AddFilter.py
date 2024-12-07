from PIL import Image, ImageDraw, ImageFilter

filters = {
    "Blur": ImageFilter.BLUR,                      # Simple blur effect
    "Contour": ImageFilter.CONTOUR,                # Highlights edges
    "Detail": ImageFilter.DETAIL,                  # Enhances details
    "Edge Enhance": ImageFilter.EDGE_ENHANCE,      # Enhances edges
    "Emboss": ImageFilter.EMBOSS,                  # Creates a 3D-like effect
    "Find Edges": ImageFilter.FIND_EDGES,          # Highlights edges
    "Sharpen": ImageFilter.SHARPEN,                # Sharpens the image (basic)
    "Smooth": ImageFilter.SMOOTH,                  # Smoothens the image
    "Box Blur": ImageFilter.BoxBlur(1),            # Box blur with specified radius (calculates the average value)
    "Gaussian Blur": ImageFilter.GaussianBlur(5),  # Gaussian blur with specified radius
    "Unsharp Mask": ImageFilter.UnsharpMask,       # Sharpens the image by enhancing contrast around edges
    "Min Filter": ImageFilter.MinFilter(3),        # Replaces each pixel with the minimum pixel value in its neighborhood
    "Max Filter": ImageFilter.MaxFilter(3),        # Replaces each pixel with the maximum pixel value in its neighborhood
    "Median Filter": ImageFilter.MedianFilter(3),  # Replaces each pixel with the median pixel value in its neighborhood
    "Mode Filter": ImageFilter.ModeFilter(3)       # Replaces each pixel with the mode (most common value) in its neighborhood
}

if __name__== "__main__":
    for key, value in filters.items():
        with Image.open("./assets/Ford Mustang 1969.jpg") as image:
            image = image.filter(value)
            image.save(f"./modified_assets/{key} Ford Mustang 1969.jpg")
