import os
import subprocess
import json
from datetime import datetime, timedelta, timezone
import html

try:
    from kickapi import KickAPI
    kick_api = KickAPI()
except Exception:
    kick_api = None

os.makedirs("streams", exist_ok=True)
REPO_RAW = "https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main"
OFFLINE_VIDEO = f"{REPO_RAW}/streams/offline.m3u8"
DEFAULT_LOGO = "https://kick.com"

avatars = {}
if os.path.exists("avatars.json"):
    try:
        with open("avatars.json", "r", encoding="utf-8") as af:
            avatars = json.load(af)
    except Exception:
        avatars = {}

epg_kanallar = []
epg_programlar = []
kick_m3u_satirlar = [f'#EXTM3U x-tvg-url="{REPO_RAW}/kick-epg.xml"']

now = datetime.now(timezone.utc)
start_str = (now - timedelta(hours=1)).strftime("%Y%m%d%H%M%S +0000")
stop_str = (now + timedelta(hours=6)).strftime("%Y%m%d%H%M%S +0000")

def yazdir(name, stream_url):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        out.write("#EXT-X-STREAM-INF:BANDWIDTH=1500000,RESOLUTION=1280x720\n")
        out.write(stream_url + "\n")

def avatar_bul(slug):
    if slug in avatars and avatars[slug].startswith("http"):
        return avatars[slug]
    if kick_api:
        try:
            ch = kick_api.channel(slug)
            if ch and getattr(ch, "avatar", None) and str(ch.avatar).startswith("http"):
                avatars[slug] = str(ch.avatar)
                return avatars[slug]
        except Exception:
            pass
    return DEFAULT_LOGO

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

# 2. KICK KANALLARI (DOGRUDAN CANLI LINK ILE)
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            slug = url.rstrip("/").split("/")[-1].lower()
            tvg_id = f"kick.{slug}"
            gorunen_ad = slug.capitalize()
            
            logo_url = avatar_bul(slug)
            stream_url, oyun, baslik = kick_yayin_cek(url)
            aktif_link = stream_url if stream_url else OFFLINE_VIDEO
            
            # kick.m3u icine ara dosya olmadan dogrudan yayin linkini yazar
            kick_m3u_satirlar.append(
                f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-name="{gorunen_ad}" tvg-logo="{logo_url}" group-title="Kick",{gorunen_ad}\n'
                f'{aktif_link}'
            )
            
            epg_kanallar.append(f'  <channel id="{tvg_id}">\n    <display-name>{html.escape(gorunen_ad)}</display-name>\n  </channel>')
            epg_programlar.append(
                f'  <programme start="{start_str}" stop="{stop_str}" channel="{tvg_id}">\n'
                f'    <title lang="tr">{html.escape(oyun)}</title>\n'
                f'    <desc lang="tr">{html.escape(baslik)}</desc>\n'
                f'  </programme>'
            )

with open("avatars.json", "w", encoding="utf-8") as af:
    json.dump(avatars, af, ensure_ascii=False, indent=2)

with open("kick.m3u", "w", encoding="utf-8") as km:
    km.write("\n".join(kick_m3u_satirlar) + "\n")

with open("kick-epg.xml", "w", encoding="utf-8") as xml_out:
    xml_out.write('<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="merihfiliz-kick-epg">\n')
    xml_out.write("\n".join(epg_kanallar) + "\n")
    xml_out.write("\n".join(epg_programlar) + "\n</tv>\n")

# TV Kanallari + Kick Yayincilarini tek bir tr-tv.m3u dosyasinda birlestir
tum_liste = [f'#EXTM3U x-tvg-url="{REPO_RAW}/kick-epg.xml,https://www.open-epg.com/files/turkey.xml"']
if os.path.exists("tv-kanallar.m3u"):
    with open("tv-kanallar.m3u", "r", encoding="utf-8") as tvf:
        for line in tvf:
            if not line.startswith("#EXTM3U"):
                tum_liste.append(line.rstrip("\n"))

# kick.m3u icindeki baslik haric tum yayincilari ekle
tum_liste.extend(kick_m3u_satirlar[1:])

with open("tr-tv.m3u", "w", encoding="utf-8") as full_m3u:
    full_m3u.write("\n".join(tum_liste) + "\n")
