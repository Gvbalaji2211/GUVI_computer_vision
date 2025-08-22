import cv2
import numpy as np
import matplotlib.pyplot as plt


img = cv2.imread("alone man.jpg", cv2.IMREAD_GRAYSCALE)


if img is None:
    print("Error: Could not load image.")
    exit()


hist = cv2.calcHist([img], [0], None, [256], [0, 256])


plt.plot(hist)
plt.title('Histogram of Pixel Intensities')
plt.xlabel('Intensity Value')
plt.ylabel('Frequency')
plt.xlim([0, 256])  
plt.show()
