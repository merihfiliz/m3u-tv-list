import os
import subprocess
import json
import urllib.request

os.makedirs("streams", exist_ok=True)
os.makedirs("logos", exist_ok=True)
OFFLINE_VIDEO = "https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/offline.mp4"

def yazdir(name, stream_url):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        out.write("#EXT-X-STREAM-INF:BANDWIDTH=3000000,RESOLUTION=1920x1080\n")
        out.write(stream_url + "\n")

def kick_bilgi_cek(url, slug):
    try:
        raw = subprocess.check_output(
            ["streamlink", "--json", url, "best"],
            text=True
        )
        data = json.loads(raw)
        
        # Eger streamlink hata mesaji dondurduyse yayin yoktur
        if "error" in data or not data.get("url"):
            return None
            
        stream_url = data["url"].strip()
        if not stream_url.startswith("http"):
            return None

        logo_path = f"logos/{slug}.webp"
        if not os.path.exists(logo_path):
            pic_url = data.get("metadata", {}).get("thumbnail")
            if pic_url:
                req = urllib.request.Request(pic_url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=10) as r, open(logo_path, "wb") as f:
                    f.write(r.read())
        return stream_url
    except Exception as e:
        print(f"Kick Offline/Hata ({slug}): {e}")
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
                if m3u8_url.startswith("http"):
                    yazdir(name, m3u8_url)
                else:
                    yazdir(name, OFFLINE_VIDEO)
            except Exception as e:
                print(f"YouTube Offline/Hata ({name}): {e}")
                yazdir(name, OFFLINE_VIDEO)

# 2. KICK KANALLARI VE OTOMATIK LOGO
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            slug = url.rstrip("/").split("/")[-1]
            m3u8_url = kick_bilgi_cek(url, slug)
            if m3u8_url:
                yazdir(name, m3u8_url)
            else:
                yazdir(name, OFFLINE_VIDEO)
