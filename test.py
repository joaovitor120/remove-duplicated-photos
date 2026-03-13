import os
from PIL import Image
import imagehash
import shutil
from pillow_heif import register_heif_opener
from pathlib import Path

#new changes to appear in git

register_heif_opener()
images_folder_path = "C:/Users/jvbin/OneDrive/Imagens/Imagens da Câmera"
os.chdir(images_folder_path)

folders = os.listdir()
count = 0
photos_qtd_all_out = 0
images_hash = []
images_name_directory = []
os.chdir("./2021/12")
list_dir = os.listdir()
photos_qtd = len(list_dir)

num = 0
for i in list_dir:
    try:
        image = Image.open(f"./{i}")
        image_format = i[i.rfind('.'):]
        if image_format != '.png' and image_format != '.mp4':
            if image_format in ['.heic', '.heif', '.jpeg', '.jpg']:
                image = image.convert("RGB")
                image.save(i.replace(image_format, ".png"), format="PNG")
            image_name = i.replace(image_format, ".png")
            if image_name not in list_dir:
                image = image.save(image_name, format="png")
            print(f'In the directory {os.getcwd()}, the photo {image_name} was converter')
        images_name_directory.append(os.path.abspath(rf"{os.getcwd()}\{image_name}"))
        hash_value = imagehash.average_hash(image)
        images_hash.append(hash_value)
        num+=1
    except Exception as e:
        print(f"ERROR OCURRER: {e}")
        pass
num1 = 0
num2 = 0
num3 = 1
num4 = 0
img_duplicated = []
img_hash_history = []
for i in images_hash:
    img_hash = i
    name_file0 = images_name_directory[num1]
    name_file0 = name_file0[58:-4]
    img_hash_history.append(img_hash)
    for im in images_hash[num3:]:
        if num4 >= len(images_name_directory):
            num4 = len(images_name_directory)
        name_file1 = images_name_directory[num4 - 1]
        name_file1 = name_file1[58:-4]
        verification = img_hash - im
        if name_file0 == name_file1:
            img_duplicated.append(images_name_directory[num2])
        if verification < 200:
            if images_name_directory[num2] not in img_duplicated and im not in img_hash_history:
                img_duplicated.append(images_name_directory[num2])
        num2+=1
        if num4 < len(images_name_directory):
            num4+=1
    if num3 < len(images_hash):
        num3+=1
    num2 = 0
    num1+=1
print(len(img_duplicated))
for i in img_duplicated:
    file_path = Path(i)
    print(f'Attempting to remove: {file_path}')
    
    if file_path.exists():
        file_path.unlink()  # pathlib's delete method
        print(f'{file_path.name} was removed!')
    else:
        print(f'ERROR: File not found at {file_path}')