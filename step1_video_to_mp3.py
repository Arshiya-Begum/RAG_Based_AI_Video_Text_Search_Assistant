# Converts videos to mp3
import os
import subprocess

files = os.listdir("videos")
for file in files:
    print(file)
    tutorial_number = file.split("- CodeWithHarry")[0].split(" #")[1].strip()
    file_name = file.split(" Sigma Web Development Course")[0].strip()
    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])