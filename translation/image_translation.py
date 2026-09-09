import cv2 as cv
import numpy as np

img= cv.imread('Picture1.png',cv.IMREAD_GRAYSCALE ) 

rows,cols = img.shape

M = np.float32([[1,0,100],[0,1,50]])
img_trans = cv.warpAffine(img,M,(cols,rows))

M = np.float32([[1,0,50],[0,1,50]])
img_trans1 = cv.warpAffine(img,M,(cols,rows))

M = np.float32([[1,0,50],[0,1,50]])
img_trans2 =cv.warpAffine(img,M,(200,200))

cv.imshow('img',img)
cv.imshow('img translated',img_trans )
cv.imshow('img translated eq',img_trans1 )
cv.imshow('img translated clipped',img_trans2 )

cv.waitKey(0)

cv.destroyAllWindows()