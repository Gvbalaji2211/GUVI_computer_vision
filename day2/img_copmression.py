import cv2
import os


image_path = "building2.jpeg"
img = cv2.imread(image_path)


if img is None:
    print(f"Error: Could not load image '{image_path}'. Please check the file path.")
    exit()


quality_30 = 30
output_path_30 = "compressed_image_30.jpeg"
cv2.imwrite(output_path_30, img, [cv2.IMWRITE_JPEG_QUALITY, quality_30])
print(f"Image saved as '{output_path_30}' with JPEG quality = {quality_30}")


quality_90 = 90
output_path_90 = "compressed_image_90.jpeg"
cv2.imwrite(output_path_90, img, [cv2.IMWRITE_JPEG_QUALITY, quality_90])
print(f"Image saved as '{output_path_90}' with JPEG quality = {quality_90}")

size_30 = os.path.getsize(output_path_30) / 1024  
size_90 = os.path.getsize(output_path_90) / 1024 

print(f"File size (quality 30): {size_30:.2f} KB")
print(f"File size (quality 90): {size_90:.2f} KB")



