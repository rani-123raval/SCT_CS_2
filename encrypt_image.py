from PIL import Image
import random

image_path = "cyber.jpg"  
img = Image.open(image_path)
pixels = img.load()

width, height = img.size


for i in range(0, width, 2):
    for j in range(0, height, 2):
        
        if i + 1 < width and j + 1 < height:
            r1, g1, b1 = pixels[i, j]
            r2, g2, b2 = pixels[i + 1, j + 1]

            r1 = (r1 + 50) % 256
            g1 = (g1 + 50) % 256
            b1 = (b1 + 50) % 256

            r2 = (r2 + 50) % 256
            g2 = (g2 + 50) % 256
            b2 = (b2 + 50) % 256

            pixels[i, j] = (r2, g2, b2)
            pixels[i + 1, j + 1] = (r1, g1, b1)

img.save("encrypted_image.png")
print("Image encrypted and saved as 'encrypted_image.png'")