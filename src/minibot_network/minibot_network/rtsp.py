import cv2
import os

def showVideo():
    cap = cv2.VideoCapture('rtsp://jo:1@192.168.1.14:9000/')

    cap.set(3, 640)
    cap.set(4, 480)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        cv2.imshow('video', gray)

        k = cv2.waitKey(1) & 0xff
        if k == 27:
            break
    cap.release()
    cv2.destroyAllWindows()


showVideo()