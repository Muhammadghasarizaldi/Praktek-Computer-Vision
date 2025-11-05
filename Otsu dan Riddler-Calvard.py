import cv2
import numpy as np
import matplotlib.pyplot as plt

# Baca gambar dan ubah ke grayscale
image = cv2.imread("foto.jpg", cv2.IMREAD_GRAYSCALE)


#OTSU THRESHOLDING

_, otsu = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
otsu_value = _  # nilai ambang yang ditemukan otomatis

print(f"Nilai threshold Otsu: {otsu_value}")


# 2️⃣ RIDDLER-CALVARD METHOD

def riddler_calvard_threshold(img, epsilon=0.5):
    # Inisialisasi threshold awal sebagai rata-rata citra
    T = img.mean()
    while True:
        # Bagi piksel berdasarkan threshold
        lower = img[img <= T]
        upper = img[img > T]

        # Hitung rata-rata masing-masing kelompok
        mean1 = 0 if len(lower) == 0 else lower.mean()
        mean2 = 0 if len(upper) == 0 else upper.mean()

        # Hitung threshold baru
        new_T = (mean1 + mean2) / 2

        # Jika perubahan sangat kecil → berhenti
        if abs(T - new_T) < epsilon:
            break
        T = new_T
    return T

# Dapatkan nilai threshold Riddler-Calvard
rc_thresh = riddler_calvard_threshold(image)
print(f"Nilai threshold Riddler-Calvard: {rc_thresh}")

# Terapkan threshold hasil Riddler-Calvard
_, rc = cv2.threshold(image, rc_thresh, 255, cv2.THRESH_BINARY)


# TAMPILKAN HASIL

titles = ['Original', 'Otsu Thresholding', 'Riddler-Calvard Thresholding']
images = [image, otsu, rc]

plt.figure(figsize=(12, 5))
for i in range(3):
    plt.subplot(1, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()
