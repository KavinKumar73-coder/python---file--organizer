import os
import shutil

folder = r"C:\Users\LENOVO\OneDrive\Desktop\sampledownloads"
folders =["Images","PDFs","Audio","Videos","PPTX"]

for folder_name in folders:
    os.makedirs(os.path.join(folder,folder_name),exist_ok=True)
files = os.listdir(folder)
print(os.path.abspath(folder))
print(files)
print("Number of files:", len(files))

for file in files:
    if os.path.isdir(os.path.join(folder, file)):
       continue

    name,extension=os.path.splitext(file)
    if extension in [".jpg", ".jpeg", ".png",".JPG"]:
       shutil.move(
               os.path.join(folder, file),
               os.path.join(folder, "Images", file)
    )

    elif extension == ".pdf":
        shutil.move(
              os.path.join(folder, file),
              os.path.join(folder, "PDFs", file)
    )

    elif extension == ".mp3":
         shutil.move(
                os.path.join(folder, file),
                os.path.join(folder, "Audio", file)
    )

    elif extension == ".mp4":
         shutil.move(
                os.path.join(folder, file),
                os.path.join(folder, "Videos", file)
    )
    elif extension == ".pptx":
         shutil.move(
                os.path.join(folder, file),
                os.path.join(folder, "PPTX", file)
    )