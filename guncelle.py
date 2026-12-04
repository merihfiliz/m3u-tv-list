import os
import subprocess
import json

os.makedirs("streams", exist_ok=True)
OFFLINE_VIDEO = "https://raw[NOKTA]githubusercontent[NOKTA]com/merihfiliz/m3u-tv-list/main/offline[NOKTA]mp4"

def yazdir(name, stream_url, is_master=False):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        if not is_master:
            out.write("#EXT-X-STREAM-INF:BANDWIDTH=3000000,RESOLUTION=1920x1080\n")
        out.write(stream_url + "\n")

def kick_yayin_cek(url):
    try:
        raw = subprocess.check_output(
            ["streamlink", "--json", url, "best"],
            text=True
        )
        data = json.loads(raw)
        if "error" in data:
            return None, False
        
        # Oncelikle tum kaliteleri iceren master_url (otomatik kalite) alinir
        master_url = data.get("master_url")
        if master_url and master_url.startswith("http"):
            return master_url.strip(), True
            
        # Master yoksa standart en iyi yayin alinir
        stream_url = data.get("url", "").strip()
        if stream_url.startswith("http"):
            return stream_url, False
            
        return None, False
    except Exception:
        return None, False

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
                yazdir(name, m3u8_url if m3u8_url.startswith("http") else OFFLINE_VIDEO, False)
            except Exception:
                yazdir(name, OFFLINE_VIDEO, False)

# 2. KICK KANALLARI (Otomatik Kalite / Master Playlist)
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            stream_url, is_master = kick_yayin_cek(url)
            if stream_url:
                yazdir(name, stream_url, is_master)
            else:
                yazdir(name, OFFLINE_VIDEO, False)
