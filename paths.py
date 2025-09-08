import os

def main():
    path = get_videos_path()
    path1 = get_music_path()
    print(path,path1,sep='\n')
    
def get_videos_path():
    a =  os.path.join(os.path.expanduser("~"), "Videos")
    a = a + r"\%(title)s.%(ext)s"
    return a

def get_music_path():
    a =  os.path.join(os.path.expanduser("~"), "Music")
    a = a + r"\%(title)s.%(ext)s"
    return a

if __name__ == "__main__":
    main() 