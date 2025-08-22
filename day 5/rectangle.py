import cv2
import matplotlib.pyplot as plt
img=cv2.imread("alone man.jpg")
rect=cv2.rectangle(img,(30,30),(100,200),(0,200,0),1)
plt.imshow(rect)
plt.show()