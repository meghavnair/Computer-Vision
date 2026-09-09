import cv2 as cv
import numpy as np

img= cv.imread('coral.png') 

rows,cols,d = img.shape

M = cv.getRotationMatrix2D(((cols-1)/2.0,(rows-1)/2.0),90,1)
img_rot1 = cv.warpAffine(img,M,(cols,rows))

M = cv.getRotationMatrix2D(((cols-1)/2.0,(rows-1)/2.0),45,1)
img_rot2 = cv.warpAffine(img,M,(cols,rows))

M = cv.getRotationMatrix2D(((cols-1)/2.0,(rows-1)/2.0),90,0.5)
img_rot3 =cv.warpAffine(img,M,(cols,rows))

cv.imshow('img',img)
cv.imshow('img rotated 90',img_rot1 )
cv.imshow('img , rotatated 45',img_rot2 )
cv.imshow('img rotated scaled 90',img_rot3 )

cv.waitKey(0)

cv.destroyAllWindows()