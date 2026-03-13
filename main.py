import os
from PIL import Image
import imagehash
import shutil
from pillow_heif import register_heif_opener


register_heif_opener()
images_folder_path = "C:/Users/jvbin/OneDrive/Imagens/Imagens da Câmera"
os.chdir(images_folder_path)

folders = os.listdir()
count = 0
photos_qtd_all_out = 0
images_hash = []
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

