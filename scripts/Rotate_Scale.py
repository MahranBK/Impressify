from PIL import Image

def scaleByFactor(img, f):
    if f < 0:
        raise Exception("Scale factor value must be greater than 0 !")
    return img.resize((round(img.width * f), round(img.height * f)))

if __name__ == "__main__":
    with Image.open("./assets/tiger.jpg") as image:
        rotated_image = image.rotate(90, expand=True)
        scaled_image = image.resize((700,300))
        scaled_image1 = scaleByFactor(image, 1.2)
        print(scaled_image1.size)
        rotated_image.save("./modified_assets/modified_tiger.jpg")
        scaled_image1.save("./modified_assets/modified_tiger1.jpg")