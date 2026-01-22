#画像音声処理3,4回目、宿題2-2
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("/home/ike/Downloads/lenagray.bmp", cv2.IMREAD_GRAYSCALE)


# 1.垂直方向の輪郭検出

kernel = np.array([[1, 1, 1],
                    	[1, 1, 1],
                    	[1, 1, 1]], dtype=np.float32) / 9

img_blur = cv2.filter2D(img, -1, kernel)
img_blur = cv2.blur(img, (3,3))

fig = plt.figure(dpi=100, figsize = (8,8))

ax1 = fig.add_subplot(1,2,1)
ax1.set_title("Original", loc='center')
plt.imshow(img, cmap='gray')

ax2 = fig.add_subplot(1,2,2)
ax2.set_title("Blurred", loc='center')
plt.imshow(img_blur, cmap='gray')

plt.show()
