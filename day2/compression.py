
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os


image_path = "sample.jpg"
img = cv2.imread(image_path)


if img is None:
    print(f"Error: Unable to load image at path '{image_path}'")
    exit()


jpeg_compression_quality = 50  
cv2.imwrite("compressed.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, jpeg_compression_quality])
print(f"JPEG image saved with {jpeg_compression_quality}% quality.")

png_compression_level = 9  
cv2.imwrite("compressed.png", img, [cv2.IMWRITE_PNG_COMPRESSION, png_compression_level])
print(f"PNG image saved with compression level {png_compression_level}.")


webp_quality = 50 
cv2.imwrite("compressed.webp", img, [cv2.IMWRITE_WEBP_QUALITY, webp_quality])
print(f"WebP image saved with {webp_quality}% quality.")


img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)

plt.axis('off')
plt.show()











import cv2
import numpy as np
import matplotlib.pyplot as plt
img=cv2.imread("sample.jpg")
cv2.imwrite("compressed.jpg",img,[cv2.IMWRITE_JPEG_QUALITY,50])
cv2.imwrite("compressed.png",img,[cv2.IMWRITE_PNG_COMPRESSION,9])
cv2.imwrite("compressed.webp",img,[cv2.IMWRITE_WEBP_QUALITY,50])
