#画像音声処理3,4回目
import cv2
import matplotlib.pyplot as plt

#Google colabの場合
"""
from google.colab import files
uploaded = files.upload()   #2回目以降は不要
#img = cv2.imread('noisy_lena.bmp', cv2.IMREAD_UNCHANGED)
"""

#Local PCの場合。bmpの置き場は適当に変えてください
img = cv2.imread("/home/ike/Downloads/noisy_lena.bmp",cv2.IMREAD_UNCHANGED)

imgRGB=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
h,w,c = imgRGB.shape[0:3]  #height,width,color

fig = plt.figure(dpi=100, figsize=(8,8)) 

#0 original image
ax = fig.add_subplot(1,2,1)
ax.set_title("original", loc='center')
plt.imshow(imgRGB)
plt.axis("off")

#1 blur filter-00
imgRGB2 = imgRGB.copy()
for k in range(c):
    for i in range(1,h-1):
        for j in range(1,w-1):
            total = (
            	int(imgRGB[i-1][j-1][k])+int(imgRGB[i-1][j][k])+int(img[i-1][j+1][k])+
            	int(imgRGB[i][j-1][k])+int(imgRGB[i][j][k])+int(imgRGB[i][j+1][k])+ 
            	int(imgRGB[i+1][j-1][k])+int(imgRGB[i+1][j][k])+int(imgRGB[i+1][j+1][k])
            	)
            
            imgRGB2[i][j][k] = round(total/9)
           
ax = fig.add_subplot(1,2,2)
ax.set_title("Blur filter-0", loc='center')

plt.imshow(imgRGB2)
plt.axis("off")
plt.show()
