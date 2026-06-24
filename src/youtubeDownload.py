import yt_dlp
import os

def download_with_yt_dlp(url, download_path="downloads"):
    """
    Download using yt-dlp without requiring ffmpeg
    """
    # Configuration - use pre-merged formats only
    ydl_opts = {
        'cookiefile': 'cookie.txt',  # Path to your exported cookies file
        'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
        'format': 'best[ext=mp4]/best[ext=webm]/best',
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Duration: {info.get('duration', 'Unknown')} seconds")
            print(f"Uploader: {info.get('uploader', 'Unknown')}")
            
            # Start download
            print("Starting download...")
            ydl.download([url])
            print("Download completed!")
            
    except Exception as e:
        print(f"Error: {e}")

# Example usage
if __name__ == "__main__":
    video_url = input("Enter YouTube video URL: ")
    download_with_yt_dlp(video_url)