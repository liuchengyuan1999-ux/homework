import cv2
import numpy as np
from matplotlib import pyplot as plt

img = cv2.imread('Alley.jpg', 0)#读取图片灰度图


imgEqual = cv2.equalizeHist(img)#直方图均衡


plt.subplot(2, 2, 1)#以plt方式显示，二行二列左上位置
plt.imshow(img, cmap="gray")#显示原图片，颜色图谱（colormap）为黑-白
plt.title("Original")#设置图标题

plt.subplot(2, 2, 2)#二列二行右上位置
plt.imshow(imgEqual, cmap="gray")#显示均衡后图片，颜色图谱（colormap）为黑-白
plt.title("Equalized")#设置图标题

plt.subplot(2, 2, 3)#二列二行左下位置
plt.hist(img.ravel(), bins=256, range=(0, 255))#绘制原图像直方图（图像灰度数据构成一维数组，直方图柱数，灰度值范围）
plt.title("Histogram of original figure")#设置图标题
plt.xlabel("intensity")#命名x轴
plt.ylabel("pixels")#命名y轴

plt.subplot(2, 2, 4)#二列二行
plt.hist(imgEqual.ravel(), bins=256, range=(0, 255))#绘制直方图均衡后直方图
plt.title("Histogram of equalized figure")#设置图标题
plt.xlabel("intensity")#命名x轴
plt.ylabel("pixels")#命名y轴
plt.show()#显示四幅图片



