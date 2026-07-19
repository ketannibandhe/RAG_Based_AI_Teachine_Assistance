# convert the videos to mp3
#we have deleted the Whisper Folder because it was not needed.
import os
import subprocess

files = os.listdir("videos")
# print(files)

for file in files:
    print(file)

    tutorial_no = file.split(" - ")[0]
    tutorial_name = file.split(" - ")[1].replace(".mkv", "")

    print(tutorial_no)
    print(tutorial_name)
    subprocess.run(["ffmpeg","-i",f"videos/{file}",f"audios/{tutorial_no}_{tutorial_name}.mp3"])