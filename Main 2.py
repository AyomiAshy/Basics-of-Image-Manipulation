import cv2
import matplotlib.pyplot as plt
import numpy as np
img=cv2.imread("image.png")
rgb_img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
# Rotate the image by 45 degrees around its center
(h, w) = img.shape[:2]
center = (w//2, h//2)
M = cv2.getRotationMatrix2D(center, 45, 1.0) # Rotate by 45 degrees
rotated = cv2.warpAffine(img, M, (w, h))
rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image")
plt.show()
# Image brightness
brightness_matrix = np.ones(img.shape, dtype="uint8") * 50
brighter = cv2.add(img, brightness_matrix)
brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.title("Brighter Image")
plt.show()