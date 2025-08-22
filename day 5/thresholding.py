import cv2
import matplotlib.pyplot as plt


img = cv2.imread("alone man.jpg", cv2.IMREAD_GRAYSCALE)


if img is None:
    print("Error: Could not load image.")
    exit()


blurred_img = cv2.GaussianBlur(img, (5, 5), 0)


ret, binary_img = cv2.threshold(blurred_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

titles = ['Original Image', 'Grayscale Image', 'Binary Image (Otsu)']
images = [img, blurred_img, binary_img]

for i in range(3):
    plt.subplot(1, 3, i + 1)  
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')  

plt.show()
