import cv2
import numpy as np
import matplotlib.pyplot as plt
def main():
    # 读取图片
    img = cv2.imread('Road.jpeg', 0)
    if img is None:
        print("Error: Could not read image 'Road.jpeg'")
        return

    # 获取图像信息
    row, col = img.shape
    print(f'Image size: {row} x {col}')

    # 初始化角点数组
    p1 = np.zeros((4, 2), np.float32)  # 源点
    p2 = np.zeros((4, 2), np.float32)  # 目标点

    # 定义原始图像中的四个角点（源点）
    p1[0] = [290, 230]  # 左上角点
    p1[1] = [398, 230]  # 右上角点
    p1[2] = [117, 350]  # 左下角点
    p1[3] = [650, 350]  # 右下角点

    # 定义变换后的目标点
    p2[0] = [290 - 80, 100]  # 左上角点向左平移80
    p2[1] = [398+ 50, 100]  # 右上角点向右平移50
    p2[2] = [117 + 150, 500]  # 左下角点向中间平移
    p2[3] = [650 - 150, 500]  # 右下角点向中间平移

    print("Source points (p1):")
    for i, point in enumerate(p1):
        print(f"P{i + 1}: ({point[0]}, {point[1]})")

    print("\nTarget points (p2):")
    for i, point in enumerate(p2):
        print(f"P{i + 1}: ({point[0]}, {point[1]})")

    # 在原图上标记四个角点（转换为彩色图以便显示红色点）
    img_with_points = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

    # 在四个角点位置画红点
    for i, point in enumerate(p1):
        x, y = int(point[0]), int(point[1])
        # 画红色圆点
        cv2.circle(img_with_points, (x, y), 6, (0, 0, 255), -1)  # 红色实心圆
        # 添加点编号标签
        cv2.putText(img_with_points, f'P{i + 1}', (x -10, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)


    # 计算透视变换矩阵
    M = cv2.getPerspectiveTransform(p1, p2)
    print("\nPerspective Transform Matrix:")
    print(M)

    # 应用透视变换
    transformed_img = cv2.warpPerspective(img, M, (col, row))

    # 转换为彩色图像并绘制红线
    transformed_color = cv2.cvtColor(transformed_img, cv2.COLOR_GRAY2BGR)

    # 绘制竖直线
    cv2.line(transformed_color, (230, 0), (230, row), (0, 0, 255), 2)
    cv2.line(transformed_color, (450, 0), (450, row), (0, 0, 255), 2)

    plt.figure(figsize=(12, 6))

    # 第一张图：带标记的原图
    plt.subplot(1, 2, 1)
    # 将BGR转换为RGB以便matplotlib正确显示
    img_rgb = cv2.cvtColor(img_with_points, cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.title('Original Image with Points')
    plt.axis('off')  # 不显示坐标轴

    # 第二张图：变换后的图像
    plt.subplot(1, 2, 2)
    # 将BGR转换为RGB
    transformed_rgb = cv2.cvtColor(transformed_color, cv2.COLOR_BGR2RGB)
    plt.imshow(transformed_rgb)
    plt.title('Transformed Image with Lines')
    plt.axis('off')  # 不显示坐标轴

    # 调整子图间距
    plt.tight_layout()

    # 保存合并的图像
    plt.savefig('task1_comparison_result.jpg', dpi=300, bbox_inches='tight')

    # 显示图像
    plt.show()

    print("\nPress any key to close windows...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()