import os
import subprocess

os.makedirs("streams", exist_ok=True)

with open("youtube_kanallar.txt", "r", encoding="utf-8") as f:
    for line in f:
        if "|" not in line:
            continue
        name, url = [x.strip() for x in line.split("|", 1)]
        try:
            m3u8_url = subprocess.check_output(
                ["yt-dlp", "-g", "-f", "best", url],
                text=True
            ).strip().splitlines()[0]

            with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
                out.write("#EXTM3U\n")
                out.write("#EXT-X-STREAM-INF:BANDWIDTH=3000000,RESOLUTION=1920x1080\n")
                out.write(m3u8_url + "\n")
        except Exception as e:
            print(f"Hata ({name}): {e}")