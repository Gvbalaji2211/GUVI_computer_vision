import cv2
import matplotlib.pyplot as plt

# Load the image
img = cv2.imread("image.jpg")

# Check if the image is loaded correctly
if img is None:
    print("Error: Could not load image.")
    exit()

# Convert the image to grayscale (SIFT works on grayscale images)
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Create a SIFT detector object
sift = cv2.SIFT_create()

# Detect keypoints and descriptors
keypoints, descriptors = sift.detectAndCompute(gray_img, None)

# Draw keypoints on the image
img_keypoints = cv2.drawKeypoints(img, keypoints, None)

# Display the image with keypoints
plt.imshow(cv2.cvtColor(img_keypoints, cv2.COLOR_BGR2RGB))
plt.title("SIFT Keypoints")
plt.axis("off")
plt.show()

# Print number of keypoints detected
print(f"Number of keypoints detected: {len(keypoints)}")
