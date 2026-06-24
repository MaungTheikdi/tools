import os
import socket
from urllib.error import URLError

from pytubefix import YouTube
from pytubefix.cli import on_progress


def _check_network(host="www.youtube.com"):
    """Return True if the host can be resolved, otherwise print a hint."""
    try:
        socket.gethostbyname(host)
        return True
    except socket.gaierror:
        print("Cannot reach YouTube (DNS failed). Check your internet/proxy settings.")
        return False


def _proxy_settings():
    """Pick up proxy configuration from the environment if available."""
    https_proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    http_proxy = os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy")
    if https_proxy or http_proxy:
        return {"https": https_proxy or http_proxy, "http": http_proxy or https_proxy}
    return None


def download_video(url, download_path="downloads"):
    if not _check_network():
        return

    os.makedirs(download_path, exist_ok=True)
    proxies = _proxy_settings()

    try:
        yt = YouTube(
            url,
            on_progress_callback=on_progress,
            allow_oauth_cache=True,
            use_oauth=False,
            proxies=proxies,
        )

        print(f"Title: {yt.title}")
        stream = yt.streams.filter(progressive=True).get_highest_resolution()
        if stream is None:
            raise RuntimeError("No progressive streams available for this video.")

        print("Downloading...")
        stream.download(output_path=download_path)
        print("\nDownload completed successfully!")

    except URLError as e:
        if isinstance(getattr(e, "reason", None), socket.gaierror):
            print("Network lookup failed. Verify DNS or set HTTP(S)_PROXY and try again.")
        else:
            print(f"Network error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    video_url = input("Enter YouTube URL: ").strip()
    if video_url:
        download_video(video_url)
    else:
        print("No URL provided.")
