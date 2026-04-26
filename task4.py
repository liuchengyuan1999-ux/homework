import cv2
import numpy as np
from matplotlib import pyplot as plt
img = cv2.imread('Sakura.jpeg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# 创建10×10滤波核
kernel = np.zeros((10, 10))
value = 1
for i in range(10):
    for j in range(10):
        kernel[i, j] = value
        value += 1

# 计算总和并归一化
kernel_sum = np.sum(kernel)
kernel = kernel / kernel_sum

print("滤波核总和:", kernel_sum)
print("滤波核形状:", kernel.shape)
print("滤波核前几行:\n", kernel[:3, :3])  # 显示前3行前3列

newImg = cv2.filter2D(img, -1, kernel)

plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title("Origin")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(newImg)
plt.title("Filtered")
plt.axis('off')


plt.tight_layout()
plt.savefig('task4.png', dpi=300, bbox_inches='tight')
plt.show()
cv2.waitKey()
cv2.destroyAllWindows()