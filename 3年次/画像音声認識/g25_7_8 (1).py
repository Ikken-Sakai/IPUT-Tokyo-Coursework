#拡散的ディザ(5/2023)
#xxxxのところにコードを入れてください
#下記11,12行目とは異なる誤差拡散法を定義して、コーディング＋実行してください
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

"""
1/37[  * 12 9]
    [7 5 3  1]
"""
rate = [12/37,9/37,7/37,5/37,3/37,1/37]
img = cv2.imread("/home/ike/Downloads/lenagray.bmp",cv2.IMREAD_GRAYSCALE)
cv2.imread("/home/ike/Downloads/lenagray.bmp",cv2.IMREAD_GRAYSCALE)
imgf = img.astype(np.float64)               #floatに変換
fig = plt.figure(dpi=100, figsize=(8,8))

#[1] original
ax = fig.add_subplot(1,3,1)
ax.set_title("orig",fontsize=20)
plt.imshow(img,cmap='gray')
plt.axis("off")

h,w = img.shape[0:2]
th =127     #threshold
ret,img2 = cv2.threshold(img,th,255,cv2.THRESH_BINARY)  
#img2は、単にimgと同じ空の画像を作成するのでも勿論OK
ax = fig.add_subplot(1,3,2)
#ax.set_title("thre="+str(ret),fontsize=20)
ax.set_title("thre="+str(127),fontsize=20)
plt.imshow(img2,cmap='gray')
plt.axis("off")

#dither
for i in range(h-2):
    for j in range(2,w-2):
        if imgf[i][j]>th: img2[i][j]=255
        else:img2[i][j]=0
        res = imgf[i][j]-img2[i][j]
        imgf[i+0][j+1] += res*rate[0]
        imgf[i+0][j+2] += res*rate[1]
        imgf[i+1][j-1] += res*rate[2]
        imgf[i+1][j+0] += res*rate[3]
        imgf[i+1][j+1] += res*rate[4]
        imgf[i+1][j+2] += res*rate[5]

ax = fig.add_subplot(1,3,3)
ax.set_title("dither",fontsize=20)
plt.imshow(img2,cmap='gray')
plt.axis("off")
plt.show()

dst = img2
cv2.imwrite("hw4.png", dst)
