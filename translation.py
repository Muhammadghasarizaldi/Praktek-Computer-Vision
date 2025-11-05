import cv2
import numpy as np

# Langsung tentukan path gambar di sini
image_path = "foto.jpg"  
image = cv2.imread(image_path)

cv2.imshow("Original", image)

M = np.float32([[1, 0, 25], [0, 1, 50]])
shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Shifted Down and Right", shifted)

M = np.float32([[1, 0, -50], [0, 1, -90]])
shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Shifted Up and Left", shifted)

cv2.waitKey(0)
cv2.destroyAllWindows()
