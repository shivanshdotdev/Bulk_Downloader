import yt_dlp
import ui

output_path = "c:/Users/shiva/Desktop/%(title)s.%(ext)s"

with open("urls.txt", 'r') as file:
    urls = file.readlines()

def main():
    options = ui.start_window()
    print(options)
    if options:
        download(options)

def download(ydl_opts):
    with yt_dlp.YoutubeDL(ydl_opts) as ydl: # type: ignore
        for url in urls:
            ydl.download([url])

if __name__=="__main__":
    main()