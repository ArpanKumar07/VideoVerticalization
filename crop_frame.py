import cv2

cap = cv2.VideoCapture("input/test.mp4")

if not cap.isOpened():
    print("error,could not open")
    exit()

ret , frame = cap.read()

if ret == False:
    print('error,could not read frame')
    exit()
else:
    cv2.imwrite("frame.jpg",frame)

croppedFrame = frame[0:1080, 656:1264]

cv2.imshow("extracted frame:",frame)
cv2.waitKey(0)

cv2.imshow("cropped frame : ", croppedFrame)
cv2.waitKey(0)

cv2.destroyAllWindows()

print("original frame : ", frame.shape())
print("cropped :", croppedFrame())


cap.release()