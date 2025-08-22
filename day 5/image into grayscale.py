import cv2
import matplotlib.pyplot as plt


img = cv2.imread("alone man.jpg")


if img is None:
    print("Error: Could not load image.")
    exit()


gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


titles = ['Original Image', 'Grayscale Image']
images = [img, gray_img]

for i in range(2):
    plt.subplot(1, 2, i + 1)  
    plt.imshow(images[i], cmap='gray')  
    plt.title(titles[i])
    plt.axis('off') 

plt.show()
