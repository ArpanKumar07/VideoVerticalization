import cv2

cap = cv2.VideoCapture('input/test.mp4')

if not cap.isOpened():
    print("error , could not open video")
    exit()

ret,frame = cap.read()

cv2.imwrite("frame.jpg",frame)

resizedFrame = cv2.resize(frame,(960,540))

cv2.imshow("extracted frame",frame)
cv2.waitKey(0)
cv2.imshow("resized frame",resizedFrame)
cv2.waitKey(0)
cv2.destroyAllWindows()
cap.release()

print("Original:", frame.shape)
print("Resized:", resizedFrame.shape)