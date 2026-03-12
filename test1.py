import os
from PIL import Image
import imagehash
import shutil
from pillow_heif import register_heif_opener
import time

register_heif_opener()
images_folder_path = "C:/Users/jvbin/OneDrive/Imagens/Imagens da Câmera"
os.chdir(images_folder_path)
path = "./2021/12"
folders = os.listdir()
count = 0
photos_qtd_all_out = 0
images_hash = []
images_name_directory = []
os.chdir(path)
list_dir = os.listdir()
photos_qtd = len(list_dir)

num = 0
for i in list_dir:
    try:
        original_path = f"{path}/{i}"
        image = Image.open(f"./{i}")
        image_format = i[i.rfind('.'):]
        if image_format not in [".mp4", ".png"]:
            image_name = i.replace(image_format, ".png")
            png_path = f"{path}/{image_name}"
            if not os.path.exists(png_path):
                image.save(image_name, format="PNG")
                converted = True
            for _ in range(4):
                if os.path.exists(png_path):
                    print(f"Sucesso, {png_path} encontrado!")
                    break
                time.sleep(0.5)

            hash_image_path = png_path if converted else original_path
            image_for_hash = Image.open(hash_image_path)
            full_png_path = os.path.abspath(png_name)              
            images_name_directory.append(full_png_path)
            hash_value = imagehash.average_hash(image_for_hash)
            images_hash.append(hash_value)
            print(f'In the directory {os.getcwd()}, the photo {image_name} was converter')

    except FileNotFoundError as e:
        print(f"Arquivo não encontrado após tentativa: {e}")
    except Exception as e:
        print(f"Erro processando {i}: {type(e).__name__} - {e}")
        num+=1
print(len(images_hash))
print(len(images_name_directory))
num1 = 0
num2 = 0
num3 = 1
img_duplicated = []
img_hash_history = []
for i in images_hash:
    img_hash = i
    img_hash_history.append(img_hash)
    for im in images_hash[num3:]:
        verification = img_hash - im
        if verification < 10:
            if images_name_directory[num2] not in img_duplicated and im not in img_hash_history:
                img_duplicated.append(images_name_directory[num2])
        num2+=1
    if num3 < len(images_hash):
        num3+=1
    num2 = 0
    num1+=1
print(len(img_duplicated))
for i in img_duplicated:
    print(i)

"""
for i in folders:
    os.chdir(f"./{i}")
    
    folders_inside = os.listdir()
    
    for folder in folders_inside:
        os.chdir(f"./{folder}")
        #print(os.getcwd())
        list_dir = os.listdir()
        photos_qtd = len(list_dir)
        if photos_qtd != 0:
            photos_qtd_all_in = 0
            photos_qtd_all_in += photos_qtd 
            #print(photos_qtd_all_in)
            photos_qtd_all_out = photos_qtd_all_in + photos_qtd_all_out
            try:
                for i in list_dir:
                    try:
                        if i == "20220504_164514000_iOS.png":
                            pass
                        else:
                            image = Image.open(f"./{i}")
                            image_format = i[i.rfind('.'):]
                            if image_format != '.png' and image_format != '.mp4':
                                image_name = i.replace(image_format, ".png")
                                image.save(image_name, format="png")
                                print(f'In the directory {os.getcwd()}, the photo {image_name} was converter')
                            hash_value = imagehash.average_hash(image)
                            images_hash.append(hash_value)
                    except FileNotFoundError:
                        print(f"Erro com o arquivo {i}")
                        pass
                os.chdir("../")
            except Exception as e:
                print(e)
                pass
        else:
            os.chdir("../")
            shutil.rmtree(f'{folder}')
            print(f"Folder {folder} was removed because it was empty")
        
    
    
    os.chdir("../")

print(f'You have {photos_qtd_all_out} photos in total')
print(len(images_hash))

"""