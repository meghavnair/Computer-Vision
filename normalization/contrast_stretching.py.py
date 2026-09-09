import numpy as np
import cv2 as cv

img= cv.imread('image.png',cv.IMREAD_GRAYSCALE ) 

print(img.shape)

c=np.min(img)
d=np.max(img)

a=0
b=255

s=(b-a)/(d-c)

newimg=((img-c)*s+a).astype('uint8')

print(newimg.shape)

cv.imshow('img',img)
cv.imshow('img enhanced',newimg)

cv.waitKey(0)
cv.destroyAllWindows()
