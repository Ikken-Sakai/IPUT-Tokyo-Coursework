#affine - 時間変化
import cv2
import numpy as np

try:
    capture = cv2.VideoCapture(0)
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        
    first = True
    a,b,e,c,d,f = 0.0,0.3,0.5,0.2,1.0,1.0
    while(True):
        ret, frame = capture.read()
        if ret == False:
            print('no video captured')
            break
        affin_trans =np.array([[a,b,e],[c,d,f]])
        dst = cv2.warpAffine(frame, affin_trans, (width*2, height))
        if first==True:
            print("affin_trans=",affin_trans)
            print("type=",type(affin_trans))
            first = False       
        
        cv2.imshow('Ikken Sakai', dst)
        if cv2.waitKey(1) & 0xFF == ord(' '):
            break
        a += 0.005
        if a>1.5:a=0.5
    capture.release()
    cv2.destroyAllWindows()
except:
    import sys
    print("Error:", sys.exc_info()[0])
    print(sys.exc_info()[1])
    import traceback
    print(traceback.format_tb(sys.exc_info()[2]))
