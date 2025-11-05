import cv2
import matplotlib.pyplot as plt

# Baca gambar dan ubah ke grayscale
image = cv2.imread("foto.jpg", cv2.IMREAD_GRAYSCALE)

# Hitung histogram
hist = cv2.calcHist([image], [0], None, [256], [0, 256])

# Tampilkan gambar dan histogram
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.title("Gambar Grayscale")
plt.imshow(image, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title("Histogram Intensitas")
plt.plot(hist, color='black')
plt.xlabel("Intensitas Piksel (0–255)")
plt.ylabel("Jumlah Piksel")

plt.tight_layout()
plt.show()
