#convert videos to mp3
import os
import subprocess

files=os.listdir("Videos")
print(files)

for file in files:
    parts = file.split('#')
    if len(parts) > 1:  # Ensure there's something after '#'
        num_part = parts[1].split()[0]   # Get first word after '#'
        file_name=file.split(" ｜ ")[0]
        print(num_part,file_name)
        subprocess.run(["ffmpeg","-i",f"Videos/{file}",f"audios/{num_part}_{file_name}.mp3"])
        