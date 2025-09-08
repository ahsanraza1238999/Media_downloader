import os
import flag
import urls
import paths
import audio
import video
import msvcrt

video_path = paths.get_videos_path()
music_path = paths.get_music_path()

def main():
    url_in = input("Enter URLs: ")
    url_lst = urls.url(url_in)
    option = flag.option(url_lst)
    print(option)
    if option == 'a':
        for i in url_lst:
            a = options()
            download(i,a)
    else:
        a = options()
        download(url_lst,a)
    
def download(urlss,a):
    if a == 'a':
        audio.audio(urlss,music_path)
    elif a == 'c':
        pass
    else:
        video.video(urlss,video_path)
    
def options():
    while True:
        print("Press A for audio\nPress V for video")
        i = msvcrt.getch()
        
        if i == b'a' or i == b'A':
            return 'a'
        elif i == b'v' or i == b'V':
            return 'v'
        elif i == b'c' or i == b'C':
            return 'c'
        else:
            os.system("cls")
            
if __name__ == "__main__":
    main()