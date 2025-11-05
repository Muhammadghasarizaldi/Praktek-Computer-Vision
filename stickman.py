import cv2
import numpy as np

 #Buat kanvas berwarna putih 400x400
canvas = np.ones((400, 400, 3), dtype="uint8") * 255

# Buat grid (setiap 50 piksel)
for i in range(0, 401, 50):
    cv2.line(canvas, (i, 0), (i, 400), (200, 200, 200), 1)  # garis vertikal
    cv2.line(canvas, (0, i), (400, i), (200, 200, 200), 1)  # garis horizontal

# Tentukan titik pusat stickman
center_x, center_y = 200, 200

# Gambar kepala
cv2.circle(canvas, (center_x, center_y - 60), 20, (0, 0, 0), 2)

# Gambar badan
cv2.line(canvas, (center_x, center_y - 40), (center_x, center_y + 40), (0, 0, 0), 2)

# Gambar tangan
cv2.line(canvas, (center_x - 30, center_y - 20), (center_x + 30, center_y - 20), (0, 0, 0), 2)
# Gambar kaki
cv2.line(canvas, (center_x, center_y + 40), (center_x - 30, center_y + 80), (0, 0, 0), 2)
cv2.line(canvas, (center_x, center_y + 40), (center_x + 30, center_y + 80), (0, 0, 0), 2)

# Tampilkan hasil
cv2.imshow("Stickman in Grid", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
