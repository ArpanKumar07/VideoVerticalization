import cv2
import os
import subprocess

def add_audio(video_path, output_path, final_path):

    command = [
        "ffmpeg",
        "-loglevel", "error",
        "-i", output_path,
        "-i", video_path,
        "-map", "0:v:0",
        "-map", "1:a:0?",
        "-c", "copy",
        final_path
    ]

    subprocess.run(command, check=True)

# os.makedirs('output', exist_ok=True)
# video_path = input("enter video path: ").strip()

def convert_video(video_path, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)

    if not os.path.isfile(video_path):
        print("Error: File does not exist.")
        exit()
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("error,could not open the video")
        exit()

    # to retrieve the original video's FPS

    fps = cap.get(cv2.CAP_PROP_FPS)
    print("FPS:", fps)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print("Total Frames:", total_frames)

    width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    print("width :",width)
    height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    print("height : ",height)

    aspect_ratio = width / height

    if aspect_ratio > 1:
        print('Landscape Video')
    elif aspect_ratio < 1:
        print('Portrait Video')
    else:
        print('Square Video')

    target_ratio = 9 / 16
    if aspect_ratio > target_ratio:

        print('Input is wider than target ratio')

        crop_width = int(height * target_ratio)
        crop_width = crop_width - (crop_width % 2)

        start_x = int((width - crop_width) / 2)
        end_x = start_x + crop_width

        start_y = 0
        end_y = height


    elif aspect_ratio < target_ratio:

        print('Input is narrower than target ratio')

        crop_height = int(width / target_ratio)
        crop_height = crop_height - (crop_height % 2)

        start_y = int((height - crop_height) / 2)
        end_y = start_y + crop_height

        start_x = 0
        end_x = width


    else:

        print('Input already matches target ratio')

        start_x = 0
        end_x = width

        start_y = 0
        end_y = height

    # ret,frame = cap.read()

    # if ret == False:
    #     print("could not read frame")
    #     exit()
    # else:
    #     cv2.imshow("original frame ",frame)
    #     cv2.waitKey(0)

    # croppedFrame = frame[0:int(height), int(start_x):int(end_x)]
    # cv2.imshow("Cropped Frame", croppedFrame)
    # cv2.waitKey(0)
    # print("Original:", frame.shape)
    # print("Cropped:", croppedFrame.shape)
    # cap.release()
    # cv2.destroyAllWindows()

    filename = os.path.basename(video_path)

    name, extension = os.path.splitext(filename)

    output_path = os.path.join(output_dir, name + '_vertical.mp4')

    final_path = os.path.join(output_dir, name + '_vertical_with_audio.mp4')

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')

    output_width = 720
    output_height = 1280

    out = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (output_width,output_height)
    )
    if not out.isOpened():
        print("Error: Could not create output video.")
        exit()
    processedFrame = 0
    while True:
        ret, frame = cap.read()

        if not ret:
            break

        croppedFrame = frame[int(start_y):int(end_y), int(start_x):int(end_x)]
        resizedFrame = cv2.resize(croppedFrame, (output_width,output_height))
        out.write(resizedFrame)
        # print("Processing frame...")
        processedFrame += 1
        progress = round((processedFrame/total_frames ) * 100,2)
        print(f'progress :{progress}%')


    cap.release()
    out.release()

    print("Adding original audio...")

    add_audio(video_path, output_path, final_path)

    print("Video conversion completed successfully!")
    print("Output saved at:", final_path)

    return final_path

if __name__ == "__main__":
    video_path = input("Enter video path: ").strip()
    convert_video(video_path)