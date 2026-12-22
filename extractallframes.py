import cv2

cap = cv2.VideoCapture('input/test.mp4')

if not cap.isOpened():  
    print("Error: Could not open video.")
    exit()

ret , frame = cap.read()

if ret == False:
    print("Error: Could not read frame.")
    exit()
else : 
    frame_count = 0
    saved_count = 0
    while ret:
        if frame_count % 30 == 0:  # Save every 30th frame
            cv2.imwrite(f'output/frame_{frame_count}.jpg', frame)
            saved_count += 1
        ret, frame = cap.read()
        frame_count += 1   
    print("total frames extracted: ", frame_count)
    print("total frames saved: ", saved_count)
cap.release()
