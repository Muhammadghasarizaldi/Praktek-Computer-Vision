import cv2
import numpy as np

# Baca gambar
image = cv2.imread("foto.jpg")
cv2.imshow("Original", image)

# Buat mask hitam dengan ukuran sama seperti gambar
mask = np.zeros(image.shape[:2], dtype="uint8")

# Gambar lingkaran putih di mask (area yang mau ditampilkan)
cv2.circle(mask, (200, 200), 100, 255, -1)

cv2.imshow("Mask", mask)

# Terapkan mask ke gambar (bitwise AND)
masked = cv2.bitwise_and(image, image, mask=mask)
cv2.imshow("Masked Image", masked)

cv2.waitKey(0)
cv2.destroyAllWindows()
