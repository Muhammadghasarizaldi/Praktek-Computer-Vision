import cv2
import numpy as np

# Baca gambar
image = cv2.imread("foto.jpg")  
cv2.imshow("Original", image)

# Ambil ukuran gambar
(h, w) = image.shape[:2]
center = (w // 2, h // 2)  # titik tengah gambar

# ===== Rotasi 45 derajat searah jarum jam =====
M = cv2.getRotationMatrix2D(center, 45, 1.0)  # (titik_pusat, sudut, skala)
rotated = cv2.warpAffine(image, M, (w, h))
cv2.imshow("Rotated 45 Degrees", rotated)

# ===== Rotasi 90 derajat berlawanan arah jarum jam =====
M = cv2.getRotationMatrix2D(center, -90, 1.0)
rotated2 = cv2.warpAffine(image, M, (w, h))
cv2.imshow("Rotated -90 Degrees", rotated2)

cv2.waitKey(0)
cv2.destroyAllWindows()
