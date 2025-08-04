from settings import *
import os
def import_images(*path, format='png'):
    base_dir = r'C:\Users\sahas\OneDrive\Desktop\PythonProject'
    full_path = os.path.join(base_dir, *path) + f'.{format}'
    return pygame.image.load(full_path).convert_alpha() if True else pygame.image.load(full_path).convert_alpha()
def import_folder(*path):
    frames = []
    for folder_path,_,file_name in walk(join(*path)):
        for file_names in sorted(file_name,key= lambda name: int(name.split('.')[0])):
            full_path = join(folder_path,file_names)
            frames.append(pygame.image.load(full_path))
    return frames

