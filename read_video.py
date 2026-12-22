import cv2

video_path = 'input/test.mp4'

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("error : could not open video ")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

duration = total_frames / fps

print("VIDEO INFORMATION")
print("------------------")

print("Width:", width)
print("Height:", height)
print("FPS:", fps)
print("Total Frames:", total_frames)
print("Duration:", round(duration, 2), "seconds")

cap.release()