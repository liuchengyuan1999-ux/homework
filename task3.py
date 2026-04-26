import cv2
import numpy as np
from matplotlib import pyplot as plt

# 读取彩色图像
img_color = cv2.imread('Alley.jpg')
img_color = cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB)  # 将BGR转换为RGB

# 将RGB三通道分别进行直方图均衡化
# 分割RGB三个通道
b, g, r = cv2.split(img_color)

# 对每个通道分别进行直方图均衡化
b_equalized = cv2.equalizeHist(b)
g_equalized = cv2.equalizeHist(g)
r_equalized = cv2.equalizeHist(r)

# 合并均衡化后的通道
img_equalized_rgb = cv2.merge([b_equalized, g_equalized, r_equalized])

# 创建可视化布局
plt.figure(figsize=(15, 10))

# 左：原始彩色图像
plt.subplot(3, 3, 1)
plt.imshow(img_color)
plt.title("Original Color Image")
plt.axis('off')

# 右：分别均衡化后的图像
plt.subplot(3, 3, 2)
plt.imshow(img_equalized_rgb)
plt.title("Equalized (RGB channels separately)")
plt.axis('off')

#显示直方图
#红色  原始图像R通道直方图
plt.subplot(3, 3, 4)
plt.hist(r.ravel(), bins=256, range=(0, 255), color='red', alpha=0.7)
plt.title("Original Red Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

# 绿色 原始图像G通道直方图
plt.subplot(3, 3, 5)
plt.hist(g.ravel(), bins=256, range=(0, 255), color='green', alpha=0.7)
plt.title("Original Green Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

# 蓝色: 原始图像B通道直方图
plt.subplot(3, 3, 6)
plt.hist(b.ravel(), bins=256, range=(0, 255), color='blue', alpha=0.7)
plt.title("Original Blue Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

# 均衡化后的R通道直方图
plt.subplot(3, 3, 7)
plt.hist(r_equalized.ravel(), bins=256, range=(0, 255), color='red', alpha=0.7)
plt.title("Equalized Red Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

# 均衡化后的G通道直方图
plt.subplot(3, 3, 8)
plt.hist(g_equalized.ravel(), bins=256, range=(0, 255), color='green', alpha=0.7)
plt.title("Equalized Green Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

# 均衡化后的B通道直方图
plt.subplot(3, 3, 9)
plt.hist(b_equalized.ravel(), bins=256, range=(0, 255), color='blue', alpha=0.7)
plt.title("Equalized Blue Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")
plt.tight_layout()

# 保存第一张图片
plt.savefig('task3_1.png', dpi=300, bbox_inches='tight')
plt.show()


# 将图像转换为HSV空间，只对V通道进行直方图均衡化
# 将RGB图像转换为HSV颜色空间
img_hsv = cv2.cvtColor(img_color, cv2.COLOR_RGB2HSV)

# 分离HSV三个通道
h, s, v = cv2.split(img_hsv)

# 只对V（亮度）通道进行直方图均衡化
v_equalized = cv2.equalizeHist(v)

# 合并通道，保持H和S通道不变，只替换V通道
img_hsv_equalized = cv2.merge([h, s, v_equalized])

# 将处理后的HSV图像转换回RGB颜色空间用于显示
img_equalized_hsv = cv2.cvtColor(img_hsv_equalized, cv2.COLOR_HSV2RGB)

# 创建可视化布局
plt.figure(figsize=(15, 12))

# 第一行：图像对比
# 左上角: 原始彩色图像
plt.subplot(2, 2, 1)
plt.imshow(img_color)
plt.title("Original Color Image")
plt.axis('off')

# 右上: HSV空间V通道均衡化后的图像
plt.subplot(2, 2, 2)
plt.imshow(img_equalized_hsv)
plt.title("Equalized (HSV - V channel only)")
plt.axis('off')

# 左下: 原始V通道直方图
plt.subplot(2, 2, 3)
plt.hist(v.ravel(), bins=256, range=(0, 255), color='yellow', alpha=0.7)
plt.title("Original V Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

# 右下: 均衡化后V通道直方图
plt.subplot(2, 2, 4)
plt.hist(v_equalized.ravel(), bins=256, range=(0, 255), color='orange', alpha=0.7)
plt.title("Equalized V Channel Histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixels")

plt.tight_layout()

# 保存第二张图片
plt.savefig('task3_2.png', dpi=300, bbox_inches='tight')
plt.show()

plt.figure(figsize=(15, 10))
#原始图像
plt.subplot(1, 3, 1)
plt.imshow(img_color)
plt.title("Original Color Image")
plt.axis('off')
plt.subplot(1, 3, 2)
plt.imshow(img_equalized_rgb)
plt.title("Equalized (RGB channels separately)")
plt.axis('off')
plt.subplot(1, 3, 3)
plt.imshow(img_equalized_hsv)
plt.title("Equalized (HSV - V channel only)")
plt.axis('off')
plt.tight_layout()

# 保存第三张图片
plt.savefig('task3_3.png', dpi=300, bbox_inches='tight')
plt.show()