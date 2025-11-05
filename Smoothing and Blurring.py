import cv2
import matplotlib.pyplot as plt

# Baca gambar
image = cv2.imread("foto.jpg")

# Ubah ke RGB (karena OpenCV default-nya BGR)
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# 1️⃣ Averaging Blur
blur_averaging = cv2.blur(image, (5, 5))

# 2️⃣ Gaussian Blur
blur_gaussian = cv2.GaussianBlur(image, (5, 5), 0)

# 3️⃣ Median Blur
blur_median = cv2.medianBlur(image, 5)

# 4️⃣ Bilateral Filter
blur_bilateral = cv2.bilateralFilter(image, 9, 75, 75)

# Tampilkan hasil perbandingan
titles = ['Original', 'Averaging', 'Gaussian', 'Median', 'Bilateral']
images = [image, blur_averaging, blur_gaussian, blur_median, blur_bilateral]

plt.figure(figsize=(12, 8))
for i in range(5):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()
