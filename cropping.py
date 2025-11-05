import cv2

# Baca gambar
image = cv2.imread("foto.jpg")
cv2.imshow("Original", image)

# Dapatkan ukuran gambar
(h, w) = image.shape[:2]
print(f"Ukuran gambar asli: {w}x{h}")

# Potong sebagian (y: 50-300, x: 100-400)
cropped = image[50:300, 100:400]
cv2.imshow("Cropped Image", cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()
