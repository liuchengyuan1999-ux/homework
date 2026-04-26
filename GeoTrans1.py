import cv2
import numpy as np
from matplotlib import pyplot as plt

img = cv2.imread('Road.jpeg')
row = img.shape[0]
col = img.shape[1]

print('row = ', row)
print('col = ', col)

imgResize = cv2.resize(img, (0, 0), fx=0.5, fy=0.8)  #by setting dsize or assigning fx, fy
                                         #interpolation: cv2.INTER_XXX, default: linear
imgFlip = cv2.flip(img, 1)  # 1: upside down, 2: rightside left, 3: 180 central rotation

MAffine = cv2.getRotationMatrix2D([0, 0], 30, 1)
print(MAffine)
# MAffine = np.float32([[np.cos(np.pi/3), -np.sin(np.pi/3), 0], [np.sin(np.pi/3), np.cos(np.pi/3), 0]], )

imgAffine = cv2.warpAffine(img, MAffine, (800, 800))

cv2.imshow('Origin', img)
cv2.imshow('Resized', imgResize)
cv2.imshow('Flipped', imgFlip)
cv2.imshow('Affine Transformed', imgAffine)

cv2.waitKey()
cv2.destroyAllWindows()
