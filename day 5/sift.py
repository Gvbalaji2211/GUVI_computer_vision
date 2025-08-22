import cv2
import matplotlib.pyplot as plt


img = cv2.imread("alone man.jpg")


if img is None:
    print("Error: Could not load image.")
    exit()


gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


sift = cv2.SIFT_create()


keypoints, descriptors = sift.detectAndCompute(gray_img, None)


img_keypoints = cv2.drawKeypoints(img, keypoints, None)


plt.imshow(cv2.cvtColor(img_keypoints, cv2.COLOR_BGR2RGB))
plt.title("SIFT Keypoints")
plt.axis("off")
plt.show()


print(f"Number of keypoints detected: {len(keypoints)}")
