import os
import subprocess
import json

os.makedirs("streams", exist_ok=True)
OFFLINE_VIDEO = "https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/offline.mp4"

def yazdir(name, stream_url):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        out.write("#EXT-X-STREAM-INF:BANDWIDTH=3000000,RESOLUTION=1920x1080\n")
        out.write(stream_url + "\n")

def kick_yayin_cek(url):
    try:
        raw = subprocess.check_output(
            ["streamlink", "--json", url, "best"],
            text=True
        )
        data = json.loads(raw)
        if "error" in data or not data.get("url"):
            return None
        stream_url = data["url"].strip()
        return stream_url if stream_url.startswith("http") else None
    except Exception:
        return None

# 1. YOUTUBE KANALLARI
if os.path.exists("youtube_kanallar.txt"):
    with open("youtube_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            try:
                m3u8_url = subprocess.check_output(
                    ["yt-dlp", "--extractor-args", "youtube:player_client=tv_downgraded,web,android_vr", "-g", "-f", "best", url],
                    text=True
                ).strip().splitlines()[0]
                yazdir(name, m3u8_url if m3u8_url.startswith("http") else OFFLINE_VIDEO)
            except Exception:
                yazdir(name, OFFLINE_VIDEO)

# 2. KICK KANALLARI
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            m3u8_url = kick_yayin_cek(url)
            yazdir(name, m3u8_url if m3u8_url else OFFLINE_VIDEO)
