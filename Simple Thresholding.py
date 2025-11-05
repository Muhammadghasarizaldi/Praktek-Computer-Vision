import cv2
import matplotlib.pyplot as plt

# Baca gambar dan ubah ke grayscale
image = cv2.imread("foto.jpg", cv2.IMREAD_GRAYSCALE)

# Tentukan nilai ambang (threshold)
threshold_value = 120

# 1️⃣ Binary Threshold
_, thresh_binary = cv2.threshold(image, threshold_value, 255, cv2.THRESH_BINARY)

# 2️⃣ Binary Inverted
_, thresh_binary_inv = cv2.threshold(image, threshold_value, 255, cv2.THRESH_BINARY_INV)

# 3️⃣ Truncate
_, thresh_trunc = cv2.threshold(image, threshold_value, 255, cv2.THRESH_TRUNC)

# 4️⃣ To Zero
_, thresh_tozero = cv2.threshold(image, threshold_value, 255, cv2.THRESH_TOZERO)

# 5️⃣ To Zero Inverted
_, thresh_tozero_inv = cv2.threshold(image, threshold_value, 255, cv2.THRESH_TOZERO_INV)

# Tampilkan hasil
titles = ['Original', 'Binary', 'Binary Inv', 'Truncate', 'To Zero', 'To Zero Inv']
images = [image, thresh_binary, thresh_binary_inv, thresh_trunc, thresh_tozero, thresh_tozero_inv]

plt.figure(figsize=(12, 7))
for i in range(6):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()
