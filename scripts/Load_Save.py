from PIL import Image

if __name__ == "__main__":
    with Image.open("./assets/tiger.jpg") as image:
        print(image.size)
        image.save("./modified_assets/tiger.jpg") 
        #saving image with different format other than the original one affects its compression therefore its quality 