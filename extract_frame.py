import cv2

cap = cv2.VideoCapture('input/test.mp4')

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

ret , frame = cap.read()

if ret :
    print("Frame extracted successfully.")
    cv2.imshow("Extracted Frame", frame)
    cv2.imwrite("first_frame.jpg", frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("Error: Could not extract frame.")

cap.release()

