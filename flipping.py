import cv2
import numpy as np
import imutils

# ===== 1. Baca gambar =====
image = cv2.imread("foto.jpg") 
cv2.imshow("Original", image)




flipped_horizontal = cv2.flip(image, 1)
flipped_vertical = cv2.flip(image, 0)
flipped_both = cv2.flip(image, -1)

cv2.imshow("Flipped Horizontal", flipped_horizontal)
cv2.imshow("Flipped Vertical", flipped_vertical)
cv2.imshow("Flipped Both", flipped_both)


cv2.waitKey(0)
cv2.destroyAllWindows()
