import os
import subprocess
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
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
TURKEY_EPG_URL = "https://www.open-epg.com/files/turkey.xml"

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

def yerel_tv_epg_suz(hedef_idler):
    try:
        req = urllib.request.Request(TURKEY_EPG_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        yeni_root = ET.Element("tv", {"generator-info-name": "merihfiliz-tv-epg"})
        
        # Eslesme kolayligi icin kucuk harf ve bosluksuz harita
        norm_hedefler = {i.lower().replace(" ", ""): i for i in hedef_idler if i}
        eslesen_kaynak_id = {}
        
        for ch in root.findall("channel"):
            cid = ch.get("id", "")
            norm_cid = cid.lower().replace(" ", "")
            if norm_cid in norm_hedefler:
                eslesen_kaynak_id[cid] = norm_hedefler[norm_cid]
                ch.set("id", norm_hedefler[norm_cid])
                yeni_root.append(ch)
                
        for prog in root.findall("programme"):
            p_cid = prog.get("channel", "")
            if p_cid in eslesen_kaynak_id:
                prog.set("channel", eslesen_kaynak_id[p_cid])
                yeni_root.append(prog)
                
        tree = ET.ElementTree(yeni_root)
        tree.write("tv-epg.xml", encoding="utf-8", xml_declaration=True)
        print(f"Filtrelenen TV EPG kanal sayisi: {len(eslesen_kaynak_id)}")
    except Exception as e:
        print(f"TV EPG Filtreleme Hatasi: {e}")

# 1. YOUTUBE KANALLARI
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
                aktif_yt = m3u8_url if m3u8_url.startswith("http") else OFFLINE_VIDEO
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

# 3. SADECE SENIN TV KANALLARIN ICIN HAFIF TV-EPG.XML OLUSTUR
tv_satirlar = []
hedef_tv_idler = set()
if os.path.exists("tv-kanallar.m3u"):
    with open("tv-kanallar.m3u", "r", encoding="utf-8") as tvf:
        for line in tvf:
            if not line.startswith("#EXTM3U"):
                temiz = line.rstrip("\n")
                tv_satirlar.append(temiz)
                m = re.search(r'tvg-id="([^"]+)"', temiz)
                if m:
                    hedef_tv_idler.add(m.group(1).strip())

if hedef_tv_idler:
    yerel_tv_epg_suz(hedef_tv_idler)

# 4. TV + YOUTUBE + KICK BIRLESTIR (ARTIK SADECE KENDI HAFIF EPG DOSYALARINI KULLANIR)
tum_liste = [f'#EXTM3U x-tvg-url="{REPO_RAW}/kick-epg.xml,{REPO_RAW}/tv-epg.xml"']
tum_liste.extend(tv_satirlar)
tum_liste.extend(yt_m3u_satirlar)
tum_liste.extend(kick_m3u_satirlar[1:])

with open("tr-tv.m3u", "w", encoding="utf-8") as full_m3u:
    full_m3u.write("\n".join(tum_liste) + "\n")
