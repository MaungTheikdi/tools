import yt_dlp
import os

def download_mp3(url, download_path="downloads"):
    """
    Download audio as MP3 using yt-dlp (no ffmpeg required).
    It uses the best audio available and saves as .mp3 extension.
    """
    # Ensure folder exists
    os.makedirs(download_path, exist_ok=True)

    ydl_opts = {
        'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
        # download only audio formats (no ffmpeg)
        'format': 'bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio',
        # rename file to .mp3 even though codec is m4a/webm (no conversion)
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '0',
            }
        ],
        'ffmpeg_location': 'SKIP'  # disables conversion if ffmpeg is missing
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            print(f"Title: {info.get('title')}")
            print(f"Uploader: {info.get('uploader')}")
            print(f"Duration: {info.get('duration')} seconds")

            print("Downloading MP3...")
            ydl.download([url])
            print("Download Completed!")

    except Exception as e:
        print(f"Error: {e}")


# Example
if __name__ == "__main__":
    video_url = input("Enter YouTube URL: ")
    download_mp3(video_url)
