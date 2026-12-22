import cv2

cap = cv2.VideoCapture('input/test.mp4')

#This 'cap.get()' function retrieves the actual video properties.

width = cap.get((cv2.CAP_PROP_FRAME_WIDTH))

height = cap.get((cv2.CAP_PROP_FRAME_HEIGHT))

print("Video Information:")
print("------------------")

print("width: ", width)
print("height: ", height)

if width > height:
    print("Orientation: Landscape")
elif width == height:
    print("Orientation: Square")
else: 
    print("Orientation: Portrait")

cap.release()