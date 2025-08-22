import cv2
import matplotlib.pyplot as plt


img = cv2.imread("alone man.jpg", cv2.IMREAD_GRAYSCALE) 

if img is None:
    print("Error: Could not load image.")
    exit()


blurred_img = cv2.GaussianBlur(img, (5, 5), 0)


edges = cv2.Canny(blurred_img, 100, 200)  

titles = ['Original Image', 'Edge Detection']
images = [img, edges]

for i in range(2):
    plt.subplot(1, 2, i + 1) 
    plt.imshow(images[i], cmap='gray')  
    plt.title(titles[i])
    plt.axis('off')  

plt.show()
