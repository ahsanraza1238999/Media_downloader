import yt_dlp

def audio(urls,path):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': path,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)
        
    print("\nYour audio files have been saved to C:\\Users\\ahsan\\Music")

if __name__ == "__main__":
    audio()