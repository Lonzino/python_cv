"""
YouTube 오디오 다운로드 스크립트

사용법:
    pip install yt-dlp
    python download_youtube_audio.py

ffmpeg가 설치되어 있어야 MP3 변환이 가능합니다.
    - Windows: https://ffmpeg.org/download.html
    - Mac: brew install ffmpeg
    - Linux: sudo apt install ffmpeg
"""

import subprocess
import sys


def download_audio(url: str, output_dir: str = ".") -> None:
    """YouTube URL에서 오디오를 MP3로 다운로드합니다."""
    cmd = [
        "yt-dlp",
        "-x",                    # 오디오만 추출
        "--audio-format", "mp3", # MP3 형식으로 변환
        "--audio-quality", "0",  # 최고 품질
        "-o", f"{output_dir}/%(title)s.%(ext)s",
        url,
    ]
    print(f"다운로드 중: {url}")
    subprocess.run(cmd, check=True)
    print("다운로드 완료!")


if __name__ == "__main__":
    video_url = "https://youtu.be/CEmlYj2c1q0?si=L5LQ7pUzddDpMb_b"
    download_audio(video_url)
