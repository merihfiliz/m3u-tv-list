import os
import subprocess
import json

os.makedirs("streams", exist_ok=True)
OFFLINE_VIDEO = "https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/streams/offline.m3u8"

def yazdir(name, stream_url):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        out.write("#EXT-X-STREAM-INF:BANDWIDTH=1500000,RESOLUTION=1280x720\n")
        out.write(stream_url + "\n")

def kick_yayin_cek(url):
    try:
        # 1080p'yi tamamen pas gecip dogrudan 720p60 veya 720p ceker
        raw = subprocess.check_output(
            ["streamlink", "--json", url, "720p60,720p,480p,best"],
            text=True
        )
        data = json.loads(raw)
        if "error" in data or not data.get("url"):
            return None
        stream_url = data["url"].strip()
        return stream_url if stream_url.startswith("http") else None
    except Exception:
        return None

# 1. YOUTUBE KANALLARI (Maksimum 720p)
if os.path.exists("youtube_kanallar.txt"):
    with open("youtube_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            try:
                m3u8_url = subprocess.check_output(
                    ["yt-dlp", "--extractor-args", "youtube:player_client=tv_downgraded,web,android_vr", "-g", "-f", "best[height<=720]/best", url],
                    text=True
                ).strip().splitlines()[0]
                yazdir(name, m3u8_url if m3u8_url.startswith("http") else OFFLINE_VIDEO)
            except Exception:
                yazdir(name, OFFLINE_VIDEO)

# 2. KICK KANALLARI (720p Sabit)
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            stream_url = kick_yayin_cek(url)
            yazdir(name, stream_url if stream_url else OFFLINE_VIDEO)
