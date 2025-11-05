import cv2
import numpy as np

image = cv2.imread("foto.jpg")
cv2.imshow("Original", image)

# Tambah kecerahan (nilai +50)
bright = cv2.add(image, np.ones(image.shape, dtype=np.uint8) * 50)

# Kurangi kecerahan (nilai -50)
dark = cv2.subtract(image, np.ones(image.shape, dtype=np.uint8) * 50)

cv2.imshow("Brighter (+50)", bright)
cv2.imshow("Darker (-50)", dark)

cv2.waitKey(0)
cv2.destroyAllWindows()
