import cv2
import numpy as np

img = cv2.imread('Road.jpeg', 0)#读入图片
size = img.size#读取图片大小
shape = img.shape#图片尺寸

cv2.imshow("origin", img)#显示原图

row = shape[0]#图像行数
col = shape[1]#图像列数

print('row = ', row)#输出行数
print('col = ', col)#输出列数

p1 = np.zeros((4, 2), np.float32)#创立变量初始化全零用于存储图像变换前角点位置
p2 = np.zeros((4, 2), np.float32)#创立变量初始化全零用于存储图像变换后角点位置
p1[0] = [0, 0]              #左上角点
p1[1] = [col - 1, 0]        #右上角点
p1[2] = [0, row - 1]        #左下角点
p1[3] = [col - 1, row - 1]  #右下角点
p2[0] = [0, 0]              #左上角点不变
p2[1] = [col - 100, 99]     #右上角点左移99个像素点，下移99个像素点
p2[2] = [0, row - 1]        #左下角点不变
p2[3] = [col - 1, row - 1]  #右下角点不变
M = cv2.getPerspectiveTransform(p1, p2) #获取变换矩阵
print(M)    #输出几何变换矩阵

# M = np.float32([[0.572, 0.987, -10], [-0.86, 0.6, 0], [-0.009, 0.007, 1]])
newImg = cv2.warpPerspective(img, M, (col, row))#获取变换后图像
cv2.imshow("new image", newImg)#显示变换后图像

cv2.waitKey()
cv2.destroyAllWindows()