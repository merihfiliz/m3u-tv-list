import os
import subprocess
import json
from datetime import datetime, timedelta, timezone
import html

os.makedirs("streams", exist_ok=True)
OFFLINE_VIDEO = "https://raw[NOKTA]githubusercontent[NOKTA]com/merihfiliz/m3u-tv-list/main/streams/offline[NOKTA]m3u8"

epg_kanallar = []
epg_programlar = []

now = datetime.now(timezone.utc)
start_str = (now - timedelta(hours=1)).strftime("%Y%m%d%H%M%S +0000")
stop_str = (now + timedelta(hours=6)).strftime("%Y%m%d%H%M%S +0000")

def yazdir(name, stream_url):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        out.write("#EXT-X-STREAM-INF:BANDWIDTH=1500000,RESOLUTION=1280x720\n")
        out.write(stream_url + "\n")

def kick_yayin_cek(url):
    try:
        raw = subprocess.check_output(
            ["streamlink", "--json", url, "720p60,720p,480p,best"],
            text=True
        )
        data = json.loads(raw)
        if "error" in data or not data.get("url"):
            return None, "Çevrimdışı", "Yayıncı şu an yayında değil."
        stream_url = data["url"].strip()
        if not stream_url.startswith("http"):
            return None, "Çevrimdışı", "Yayıncı şu an yayında değil."
        
        meta = data.get("metadata") or {}
        oyun = meta.get("category") or meta.get("game") or "Canlı Yayın"
        baslik = meta.get("title") or "Kick Canlı Yayını"
        return stream_url, str(oyun), str(baslik)
    except Exception:
        return None, "Çevrimdışı", "Yayıncı şu an yayında değil."

# 1. YOUTUBE KANALLARI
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

# 2. KICK KANALLARI VE EPG VERISI
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            slug = url.rstrip("/").split("/")[-1].lower()
            tvg_id = f"kick.{slug}"
            
            stream_url, oyun, baslik = kick_yayin_cek(url)
            yazdir(name, stream_url if stream_url else OFFLINE_VIDEO)
            
            epg_kanallar.append(f'  <channel id="{tvg_id}">\n    <display-name>{html.escape(slug.capitalize())}</display-name>\n  </channel>')
            epg_programlar.append(
                f'  <programme start="{start_str}" stop="{stop_str}" channel="{tvg_id}">\n'
                f'    <title lang="tr">{html.escape(oyun)}</title>\n'
                f'    <desc lang="tr">{html.escape(baslik)}</desc>\n'
                f'  </programme>'
            )

# 3. KICK-EPG.XML OLUSTUR
with open("kick-epg.xml", "w", encoding="utf-8") as xml_out:
    xml_out.write('<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="merihfiliz-kick-epg">\n')
    xml_out.write("\n".join(epg_kanallar) + "\n")
    xml_out.write("\n".join(epg_programlar) + "\n</tv>\n")
