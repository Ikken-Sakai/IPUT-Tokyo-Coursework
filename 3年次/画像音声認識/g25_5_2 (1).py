#画像音声処理5,6回目
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import math
import sys

def affine(src,af,interp): 
    height,width = src.shape[0:2]
    a,b,c,d,e,f=af[0][0],af[0][1],af[1][0],af[1][1],af[0][2],af[1][2]

    maxx = (int)(max([a*width+e,b*height+e,a*width+b*height+e,e]))
    maxy = (int)(max([c*width+f,d*height+f,c*width+d*height+f,f]))
    
#    print("height,width,a,b,c,d,e,f,maxx,maxy=",height,width,a,b,c,d,e,f,maxx,maxy)
  
    dst = cv2.warpAffine(src, af, (maxx,maxy),flags=interp)    
    return dst

def trim_image(img, x1, y1, x2, y2):
	return img[y1:y2, x1:x2]

if __name__ == "__main__":
    img = cv2.imread("/home/ike/Downloads/pikachu.jpg")
#    img = cv2.imread("lena_q.bmp")
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    fig = plt.figure(dpi=100, figsize=(8,8)) 

    #1 nearest neighbor
    af =np.array([[2.0,0.0,0.0],[0.0,2.0,0.0]])
    trimmed = trim_image(img, 80, 40, 150, 110) #画像の左上から(x=500, y=500の位置を起点に、z=800, y=800までの範囲をトリミング
    dst = affine(trimmed,af,cv2.INTER_NEAREST) 
    ax = fig.add_subplot(2,2,1)
    ax.set_title("1.nearest neighbor", loc='center')    
    plt.imshow(dst)

    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("nearest_pikachu.png", dst)

    #2 bilinear
    af =np.array([[2.0,0.0,0.0],[0.0,2.0,0.0]])
    trimmed = trim_image(img, 80, 40, 150, 110) #画像の左上から(x=500, y=500の位置を起点に、z=800, y=800までの範囲をトリミング
    dst = affine(trimmed,af,cv2.INTER_LINEAR) 
    ax = fig.add_subplot(2,2,2)
    ax.set_title("2.bilinear", loc='center')    
    plt.imshow(dst)

    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("bilinear_pikachu.png", dst)

    #3 cubic
    af =np.array([[2.0,0.0,0.0],[0.0,2.0,0.0]])
    trimmed = trim_image(img, 80, 40, 150, 110) #画像の左上から(x=500, y=500の位置を起点に、z=800, y=800までの範囲をトリミング
    dst = affine(trimmed,af,cv2.INTER_CUBIC) 
    ax = fig.add_subplot(2,2,3)
    ax.set_title("3.cubic", loc='center')     
    plt.imshow(dst)
    plt.show()

    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("cubic_pikachu.png", dst)
