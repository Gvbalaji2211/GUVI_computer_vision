import cv2
import numpy as np
import matplotlib.pyplot as plt


img1 = cv2.imread("eye1.jpg")
img2 = cv2.imread("eye2.jpg")


if img1 is None or img2 is None:
    print("Error: Could not load images.")
    exit()


gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)


sift = cv2.SIFT_create()


keypoints1, descriptors1 = sift.detectAndCompute(gray1, None)
keypoints2, descriptors2 = sift.detectAndCompute(gray2, None)


bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)


matches = bf.match(descriptors1, descriptors2)


matches = sorted(matches, key=lambda x: x.distance)


img_matches = cv2.drawMatches(img1, keypoints1, img2, keypoints2, matches[:50], None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)


plt.imshow(cv2.cvtColor(img_matches, cv2.COLOR_BGR2RGB))
plt.title("Brute Force Matches")
plt.axis('off')
plt.show()


print(f"Number of matches found: {len(matches)}")
