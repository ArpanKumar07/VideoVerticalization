import streamlit as st
import os
import tempfile
from createverticalvideo import convert_video


st.title("Video Verticalization Tool")
st.write("Convert your videos into 9:16 vertical format.")

uploadedVideo = st.file_uploader("Upload Your Video", type =['mp4'])

if uploadedVideo is not None:
    st.success("Video uploaded successfully!")
    st.video(uploadedVideo)
    if st.button("Convert to Vertical"):

        with tempfile.TemporaryDirectory() as folder:

            video_path = os.path.join(folder, "input.mp4")

            with open(video_path, "wb") as file:
                file.write(uploadedVideo.getbuffer())

            with st.spinner("Converting your video..."):
                final_path = convert_video(video_path, folder)

            with open(final_path, "rb") as file:
                final_video = file.read()

        st.success("Video converted successfully!")

        st.download_button(
            "Download Vertical Video",
            data=final_video,
            file_name="vertical_video.mp4",
            mime="video/mp4",
            on_click="ignore"
        )