import cv2
import numpy as np

def apply_filters(image,filter_type):
    filtered_image=image.copy()
    if filter_type=="red_tint":
        filtered_image[:, :, 1]=0
        filtered_image[:, :, 2]=0
    elif filter_type=="green_tint":
        filtered_image[:, :, 0]=0
        filtered_image[:, :, 2]=0
    elif filter_type=="blue_tint":
        filtered_image[:, :, 0]=0
        filtered_image[:, :, 1]=0
    elif filter_type=="sobel":
        gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        sobel_x=cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize=3)
        sobel_y=cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize=3)
        abs_sobelx=cv2.convertScaleAbs(sobel_x)
        abs_sobely=cv2.convertScaleAbs(sobel_y)

        combined_sobel=cv2.bitwise_or(abs_sobelx,abs_sobely)
        filtered_image=cv2.cvtColor(combined_sobel,cv2.COLOR_GRAY2BGR)
    elif filter_type=="canny":
        gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        edge=cv2.Canny(gray_image,100,200)
        filtered_image=cv2.cvtColor(edge,cv2.COLOR_GRAY2BGR)

    return filtered_image

cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("cannot open camera")
    exit()
else:
    filter_type="original"
    print("press keys 'r' for red\n'b' for blue\'g' for green\'s' for sobel\n'c' for canny\n'q' for quit")
while True: 
    ret,frame=cap.read()
    if not ret:
        print("Failed to load frame")
        break
    filtered_image=apply_filters(frame,filter_type)
    cv2.imshow("Real time Filter",filtered_image)
    key=cv2.waitKey(1) & 0xFF
    if key==ord('q'):
      break
    elif key==ord('r'):
     filter_type="red_tint"
    elif key==ord('b'):
     filter_type="blue_tint"
    elif key==ord('g'):
     filter_type="green_tint"
    elif key==ord('s'):
     filter_type="sobel"
    elif key==ord('c'):
     filter_type="canny"

cap.release()
cv2.destroyAllWindows()
