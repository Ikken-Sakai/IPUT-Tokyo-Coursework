#画像音声処理3,4回目
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("/home/ike/Downloads/lenagray.bmp")
fig = plt.figure(dpi=100, figsize=(8,8))

canny1 = cv2.Canny(img,92,142) 
canny2 = cv2.Canny(img,12,114) 
canny3 = cv2.Canny(img,129,226)

ax = fig.add_subplot(1, 3, 1)
ax.set_title("canny1",fontsize=20)
plt.imshow(canny1,cmap='gray')

ax = fig.add_subplot(1, 3, 2)
ax.set_title("canny2",fontsize=20)
plt.imshow(canny2,cmap='gray')

ax = fig.add_subplot(1, 3, 3)
ax.set_title("canny3",fontsize=20)
plt.imshow(canny3,cmap='gray')

plt.show()
