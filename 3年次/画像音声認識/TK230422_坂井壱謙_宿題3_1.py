#画像音声処理5,6回目
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import math
import sys

def rotate(center,angle): 
    affine_trans = cv2.getRotationMatrix2D(center,angle,1.0) 
    return affine_trans

def affine(src,af): 
    height,width = src.shape[0:2]
    a,b,c,d,e,f=af[0][0],af[0][1],af[1][0],af[1][1],af[0][2],af[1][2]

    maxx = (int)(max([a*width+e,b*height+e,a*width+b*height+e,e]))
    maxy = (int)(max([c*width+f,d*height+f,c*width+d*height+f,f]))
    
#    print("height,width,a,b,c,d,e,f,maxx,maxy=",height,width,a,b,c,d,e,f,maxx,maxy)

    dst = cv2.warpAffine(src, af, (maxx,maxy),flags=cv2.INTER_CUBIC)    
    return dst

def flip(org, val):
	flipped = cv2.flip(org, val)
	return flipped

if __name__ == "__main__":
    img = cv2.imread("/home/ike/Downloads/jglk.jpg")

#    img = cv2.imread("c:/pythonwork/gazoonsei/img/lena.bmp")
#    img = cv2.imread("c:/pythonwork/mediajisshu/img/lena.bmp")
#    img = cv2.imread("lena_q.bmp")
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    fig = plt.figure(dpi=100, figsize=(8,8)) 

    #1 移動
    af =np.array([[1.0,0.0,450.0],[0.0,1.0,180.0]])
    dst = affine(img,af) 
    ax = fig.add_subplot(2,3,1)
    ax.set_title("1.shift", loc='center')
    plt.imshow(dst)
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out_2.png", dst)

    #2 拡大、縮小
    af =np.array([[0.6,0.0,0.0],[0.0,1.3,0.0]])
    dst = affine(img,af) 
    ax = fig.add_subplot(2,3,2)
    ax.set_title("2.resize", loc='center')
    plt.imshow(dst)
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out_3.png", dst)

    #3 回転
    center=(1500,1500)
    angle = 220
    af = rotate(center,angle)
    dst = affine(img,af) 
    ax = fig.add_subplot(2,3,3)
    ax.set_title("3.rotation", loc='center')
    plt.imshow(dst) 
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out_4.png", dst)

    #4 スキュー
    af =np.array([[1.0,0.3,0.0],[0.3,1.0,0.0]])
    dst = affine(img,af) 
    ax = fig.add_subplot(2,3,4)
    ax.set_title("4.skew", loc='center')
    plt.imshow(dst) 
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out_5.png", dst)

    #5 フリップ
	#1=左右反転, 0=上下反転, -1=上下左右反転
    af = 0
    dst = flip(img,af) 
    ax = fig.add_subplot(2,3,5)
    ax.set_title("5.flip", loc='center')
    plt.imshow(dst) 
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out_6.png", dst)

    #6 合成
    af0 =np.array([[1.0,0.3,450.0],[0.3,1.0,0.0]])
    center = (2000, 2000)
    angle = 220
    af1 =rotate(center,angle)
    dst = affine(affine(img,af0) ,af1) 
    ax = fig.add_subplot(2,3,6)
    ax.set_title("6.combination", loc='center')
    plt.imshow(dst) 
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out_7.png", dst)

    plt.show()
#画像をsaveする際の処理    
    dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)
    cv2.imwrite("out.bmp", dst)
