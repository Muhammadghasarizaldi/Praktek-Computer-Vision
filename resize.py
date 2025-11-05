import cv2

image = cv2.imread("foto.jpg")
cv2.imshow("Original", image)

# Skala (50% lebih kecil)
resized_half = cv2.resize(image, (0, 0), fx=0.5, fy=0.5)

# Skala (2x lebih besar)
resized_double = cv2.resize(image, (0, 0), fx=2.0, fy=2.0)

cv2.imshow("Half Size", resized_half)
cv2.imshow("Double Size", resized_double)

cv2.waitKey(0)
cv2.destroyAllWindows()
