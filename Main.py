import cv2
import matplotlib.pyplot as plt
# Load the image
img=cv2.imread("image.png")
# Convert to RGB
rgb_img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
plt.imshow(rgb_img)
plt.title("RGB image")
plt.show()
# Convert to Grayscale
grayscale_img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
plt.imshow(grayscale_img)
plt.title("Grayscale image")
plt.show()
# Crop the image
cropped_image=rgb_img[100:300,200:400]
plt.imshow(cropped_image)
plt.title("Cropped image")
plt.show()
