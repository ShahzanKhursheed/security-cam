import cv2
import winsound #this is inbuilt liberary

webcam = cv2.VideoCapture(0)
while True:
    _,image1 = webcam.read()
    _,image2 = webcam.read()
    diff = cv2.absdiff(image1,image2) #to det difference between 2 images
    gray = cv2.cvtColor(diff,cv2.COLOR_BGR2GRAY)
    _,thresh = cv2.threshold(gray,20,255,cv2.THRESH_BINARY)
    contours,_ = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    for c in contours:
        if cv2.contourArea(c) < 5000:
            continue
        winsound.Beep(500,100)
    
    cv2.imshow("Security camera",thresh)
    if cv2.waitKey(10)==27:
        break
webcam.release()
cv2.destroyAllWindows()

