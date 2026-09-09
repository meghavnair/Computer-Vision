import cv2 as cv
import numpy as np

# 1. Read image
img = cv.imread('gray.jpeg')

# 2. Display original image
cv.imshow('Original Image', img)

# 3. Add additive Gaussian noise
noise = np.random.normal(0, 25, img.shape)

noisy_img = img.astype(np.float32) + noise

# Keep pixel values between 0 and 255
noisy_img = np.clip(noisy_img, 0, 255).astype(np.uint8)

# Display noisy image
cv.imshow('Additive Noise', noisy_img)


# 4. Mean filtering

mean3 = cv.blur(noisy_img, (3, 3))
mean5 = cv.blur(noisy_img, (5, 5))
mean7 = cv.blur(noisy_img, (7, 7))


# 5. Box filtering

box3 = cv.boxFilter(noisy_img, -1, (3, 3))
box5 = cv.boxFilter(noisy_img, -1, (5, 5))
box7 = cv.boxFilter(noisy_img, -1, (7, 7))


# 6. Display Mean Filter results

cv.imshow('Mean Filter 3x3', mean3)
cv.imshow('Mean Filter 5x5', mean5)
cv.imshow('Mean Filter 7x7', mean7)


# 7. Display Box Filter results

cv.imshow('Box Filter 3x3', box3)
cv.imshow('Box Filter 5x5', box5)
cv.imshow('Box Filter 7x7', box7)


# 8. Wait and close
cv.waitKey(0)
cv.destroyAllWindows()