import cv2

# Membaca gambar dari file
image = cv2.imread("trex.jpg")

# Jika gambar tidak terbaca
if image is None:
    print("⚠️ Gambar tidak ditemukan, periksa path atau nama file.")
    exit()

# Menampilkan gambar asli
cv2.imshow("Original", image)
cv2.waitKey(0)

# Ambil nilai piksel di koordinat (0,0)
(b, g, r) = image[0, 0]
print("Pixel di (0,0) - Merah: {}, Hijau: {}, Biru: {}".format(r, g, b))

# Ubah piksel (0,0) jadi merah penuh
image[0, 0] = (0, 0, 255)
(b, g, r) = image[0, 0]
print("Pixel di (0,0) setelah diubah - Merah: {}, Hijau: {}, Biru: {}".format(r, g, b))

# Potong area 100x100 piksel dari pojok kiri atas
corner = image[0:100, 0:100]

cv2.imshow("Cropped", corner)
cv2.waitKey(0)

# Ganti area kiri atas 100x100 piksel jadi warna hijau
image[0:100, 0:100] = (0, 255, 0)

cv2.imshow("Updated", image)
cv2.waitKey(0)
