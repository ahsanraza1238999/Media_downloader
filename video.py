import yt_dlp

def main():
    i = input("Enter one url at a time: ")
    video(i)

def video(urls,path):
    ydl_opts = {
        'outtmpl': path
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)
    
    print("\nYour videos have been downloaded to C:\\Users\\ahsan\\Videos")

if __name__ == "__main__":
    main()
