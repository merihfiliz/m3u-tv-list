import os
import subprocess
import json
from datetime import datetime, timedelta, timezone
import html
import urllib.parse

try:
    from kickapi import KickAPI
    kick_api = KickAPI()
except Exception:
    kick_api = None

os.makedirs("streams", exist_ok=True)
REPO_RAW = "https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main"
OFFLINE_VIDEO = f"{REPO_RAW}/streams/offline.m3u8"
DEFAULT_LOGO = "https://kick.com"
YT_PROXY = "https://yt-proxy.merihfiliz.workers.dev/?url="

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
yt_m3u_satirlar = []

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

# 1. YOUTUBE KANALLARI (Cloudflare Proxy + 720p/480p Akici Kalite)
if os.path.exists("youtube_kanallar.txt"):
    with open("youtube_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            parcalar = [x.strip() for x in line.split("|")]
            if len(parcalar) == 4:
                gorunen_ad, logo_url, epg_id, url = parcalar
                kisa_ad = epg_id.replace(".", "_").lower()
            else:
                kisa_ad, url = parcalar[0], parcalar[1]
                gorunen_ad = kisa_ad
                logo_url = ""
                epg_id = ""
            
            komut = ["yt-dlp"]
            if os.path.exists("cookies.txt"):
                komut.extend(["--cookies", "cookies.txt"])
            komut.extend(["-f", "94/93/b", "-g", url])
            
            try:
                m3u8_url = subprocess.check_output(komut, stderr=subprocess.STDOUT, text=True).strip().splitlines()[-1]
                if m3u8_url.startswith("http"):
                    aktif_yt = YT_PROXY + urllib.parse.quote(m3u8_url, safe="")
                else:
                    aktif_yt = OFFLINE_VIDEO
            except Exception as e:
                print(f"YouTube Hata ({gorunen_ad}): {e}")
                aktif_yt = OFFLINE_VIDEO
                
            yazdir(kisa_ad, aktif_yt)
            yt_m3u_satirlar.append(
                f'#EXTINF:-1 tvg-id="{epg_id}" tvg-name="{gorunen_ad}" tvg-logo="{logo_url}" group-title="YouTube Canlı",{gorunen_ad}\n'
                f'{aktif_yt}'
            )

# 2. KICK KANALLARI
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

# TV + YouTube + Kick hepsini tek bir tr-tv.m3u dosyasinda birlestir
tum_liste = [f'#EXTM3U x-tvg-url="{REPO_RAW}/kick-epg.xml,https://www.open-epg.com/files/turkey.xml"']
if os.path.exists("tv-kanallar.m3u"):
    with open("tv-kanallar.m3u", "r", encoding="utf-8") as tvf:
        for line in tvf:
            if not line.startswith("#EXTM3U"):
                tum_liste.append(line.rstrip("\n"))

tum_liste.extend(yt_m3u_satirlar)
tum_liste.extend(kick_m3u_satirlar[1:])

with open("tr-tv.m3u", "w", encoding="utf-8") as full_m3u:
    full_m3u.write("\n".join(tum_liste) + "\n")
