import os
import subprocess
import json
import re
import gzip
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

EPG_KAYNAKLAR = [
    "https://epgshare01.online/epgshare01/epg_ripper_TR1.xml.gz",
    "https://epgshare01.online/epgshare01/epg_ripper_TR3.xml.gz",
    "https://www.open-epg.com/files/turkey.xml"
]

avatars = {}
if os.path.exists("avatars.json"):
    try:
        with open("avatars.json", "r", encoding="utf-8") as af:
            avatars = json.load(af)
    except Exception:
        avatars = {}

epg_kanallar = []
epg_programlar = []
kick_m3u_satirlar = ['#EXTM3U x-tvg-url="https://tr-tv.merihfiliz.workers.dev/kick-epg.xml"']
twitch_m3u_satirlar = []
yt_m3u_satirlar = []

now = datetime.now(timezone.utc)
saat_basi = now.replace(minute=0, second=0, microsecond=0)
start_str = saat_basi.strftime("%Y%m%d%H%M%S +0000")
stop_str = (saat_basi + timedelta(hours=2)).strftime("%Y%m%d%H%M%S +0000")

def yazdir(name, stream_url):
    with open(f"streams/{name}.m3u8", "w", encoding="utf-8") as out:
        out.write("#EXTM3U\n")
        out.write("#EXT-X-STREAM-INF:BANDWIDTH=1500000,RESOLUTION=1280x720\n")
        out.write(stream_url + "\n")

def avatar_bul(slug, platform="kick"):
    cache_key = f"{platform}_{slug}"
    if cache_key in avatars and avatars[cache_key].startswith("http"):
        return avatars[cache_key]
    if slug in avatars and avatars[slug].startswith("http") and platform == "kick":
        return avatars[slug]

    if platform == "kick" and kick_api:
        try:
            ch = kick_api.channel(slug)
            if ch and getattr(ch, "avatar", None) and str(ch.avatar).startswith("http"):
                avatars[cache_key] = str(ch.avatar)
                return avatars[cache_key]
        except Exception:
            pass
    elif platform == "twitch":
        try:
            req = urllib.request.Request(
                f"https://decapi.me/twitch/avatar/{slug}",
                headers={"User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                img_url = resp.read().decode("utf-8").strip()
                if img_url.startswith("http"):
                    avatars[cache_key] = img_url
                    return img_url
        except Exception:
            pass

    if platform == "kick":
        return DEFAULT_LOGO
    return "https://static-cdn.jtvnw.net/jtv_user_pictures/twitch-profile_image-8a8c5be2e3b64a9a-300x300.png"

def streamlink_yayin_ve_epg_cek(url):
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
        baslik = meta.get("title") or "Canlı Yayın"
        return stream_url, str(oyun), str(baslik)
    except Exception:
        return None, "Çevrimdışı", "Yayıncı şu an yayında değil."

def epg_tasarruf_suz(hedef_idler):
    yeni_root = ET.Element("tv", {"generator-info-name": "merihfiliz-tv-epg"})
    norm_hedefler = {i.lower().replace(" ", ""): i for i in hedef_idler if i}
    bulunan_kanallar = set()

    for kaynak_url in EPG_KAYNAKLAR:
        try:
            req = urllib.request.Request(kaynak_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                ham_veri = resp.read()
            xml_veri = gzip.decompress(ham_veri) if kaynak_url.endswith(".gz") else ham_veri
            root = ET.fromstring(xml_veri)
            
            eslesen_bu_dosya = {}
            for ch in root.findall("channel"):
                cid = ch.get("id", "")
                norm_cid = cid.lower().replace(" ", "")
                if norm_cid in norm_hedefler:
                    gercek_id = norm_hedefler[norm_cid]
                    eslesen_bu_dosya[cid] = gercek_id
                    if gercek_id not in bulunan_kanallar:
                        bulunan_kanallar.add(gercek_id)
                        ch.set("id", gercek_id)
                        for icon in ch.findall("icon"):
                            ch.remove(icon)
                        yeni_root.append(ch)
                        
            for prog in root.findall("programme"):
                p_cid = prog.get("channel", "")
                if p_cid in eslesen_bu_dosya:
                    prog.set("channel", eslesen_bu_dosya[p_cid])
                    yeni_root.append(prog)
        except Exception as e:
            print(f"EPG Kaynak Hatasi ({kaynak_url}): {e}")

    xml_bytes = ET.tostring(yeni_root, encoding="utf-8", xml_declaration=True)
    with gzip.open("tv-epg.xml.gz", "wb") as gz_out:
        gz_out.write(xml_bytes)
    print(f"Tasarruflu TV EPG olusturuldu! Eslesen kanal sayisi: {len(bulunan_kanallar)}")

import hashlib
import time

# 1. YOUTUBE KANALLARI (TVHTML5 Client + Cookies + SAPISIDHASH -> HLS M3U8)
def youtube_hls_cek(yt_url):
    try:
        cookie_str = ""
        sapisid = ""
        if os.path.exists("cookies.txt"):
            c_list = []
            with open("cookies.txt", "r", encoding="utf-8", errors="ignore") as cf:
                for cline in cf:
                    if not cline.strip() or cline.startswith("#"):
                        continue
                    parts = cline.strip().split("\t")
                    if len(parts) >= 7 and "youtube.com" in parts[0]:
                        c_list.append(f"{parts[5]}={parts[6]}")
                        if parts[5] in ("SAPISID", "__Secure-3PAPISID"):
                            sapisid = parts[6]
            cookie_str = "; ".join(c_list)

        base_headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
            "Origin": "https://www.youtube.com",
            "Referer": yt_url
        }
        if cookie_str:
            base_headers["Cookie"] = cookie_str
        if sapisid:
            ts = str(int(time.time()))
            digest = hashlib.sha1(f"{ts} {sapisid} https://www.youtube.com".encode("utf-8")).hexdigest()
            base_headers["Authorization"] = f"SAPISIDHASH {ts}_{digest}"

        req_page = urllib.request.Request(yt_url, headers=base_headers)
        page_html = urllib.request.urlopen(req_page, timeout=15).read().decode("utf-8", errors="ignore")
        
        hls_match = re.search(r'"hlsManifestUrl"\s*:\s*"([^"]+)"', page_html)
        if hls_match:
            return hls_match.group(1).replace("\\u0026", "&").replace("\\/", "/")

        vid_match = re.search(r'"videoId"\s*:\s*"([a-zA-Z0-9_-]{11})"', page_html)
        if not vid_match:
            print("YouTube: Canli videoId bulunamadi")
            return None
        video_id = vid_match.group(1)

        key_match = re.search(r'"INNERTUBE_API_KEY"\s*:\s*"([^"]+)"', page_html)
        vis_match = re.search(r'"VISITOR_DATA"\s*:\s*"([^"]+)"', page_html)
        api_key = key_match.group(1) if key_match else ""
        visitor_data = vis_match.group(1) if vis_match else ""

        api_url = f"https://www.youtube.com/youtubei/v1/player?key={api_key}&prettyPrint=false" if api_key else "https://www.youtube.com/youtubei/v1/player?prettyPrint=false"
        
        client_ctx = {
            "clientName": "TVHTML5",
            "clientVersion": "7.20261201.19.00",
            "hl": "tr",
            "gl": "TR"
        }
        if visitor_data:
            client_ctx["visitorData"] = visitor_data

        payload = json.dumps({
            "context": {"client": client_ctx},
            "videoId": video_id,
            "playbackContext": {"contentPlaybackContext": {"html5Preference": "HTML5_PREF_WANTS"}}
        }).encode("utf-8")

        api_headers = dict(base_headers)
        api_headers["Content-Type"] = "application/json"
        api_headers["User-Agent"] = "Mozilla/5.0 (SMART-TV; LINUX; Tizen 7.0) AppleWebKit/537.36 (KHTML, like Gecko) 94.0.4606.31/7.0 TV Safari/537.36"
        api_headers["X-YouTube-Client-Name"] = "7"
        api_headers["X-YouTube-Client-Version"] = "7.20261201.19.00"
        if visitor_data:
            api_headers["X-Goog-Visitor-Id"] = visitor_data

        req_api = urllib.request.Request(api_url, data=payload, headers=api_headers)
        api_res = json.loads(urllib.request.urlopen(req_api, timeout=15).read().decode("utf-8"))
        
        hls_url = api_res.get("streamingData", {}).get("hlsManifestUrl")
        if hls_url and hls_url.startswith("http"):
            return hls_url
        else:
            durum = api_res.get("playabilityStatus", {}).get("status", "BILINMIYOR")
            sebep = api_res.get("playabilityStatus", {}).get("reason", "")
            print(f"YouTube Playability ({video_id}): {durum} - {sebep}")
    except Exception as e:
        print(f"YouTube API Hatasi: {e}")
    return None

if os.path.exists("youtube_kanallar.txt"):
    with open("youtube_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line or line.strip().startswith("#"):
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
            
            aktif_yt = youtube_hls_cek(url) or OFFLINE_VIDEO
            print(f"YouTube ({gorunen_ad}): {'BASARILI' if aktif_yt != OFFLINE_VIDEO else 'OFFLINE'}")
            yazdir(kisa_ad, aktif_yt)
            yt_m3u_satirlar.append(
                f'#EXTINF:-1 tvg-id="{epg_id}" tvg-name="{gorunen_ad}" tvg-logo="{logo_url}" group-title="YouTube Canlı",{gorunen_ad}\n'
                f'{aktif_yt}'
            )

# 2. KICK KANALLARI (Canli olanlar uste siralanir)
kick_veriler = []
if os.path.exists("kick_kanallar.txt"):
    with open("kick_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            slug = url.rstrip("/").split("/")[-1].lower()
            tvg_id = f"kick.{slug}"
            temel_ad = slug.capitalize()
            
            logo_url = avatar_bul(slug, "kick")
            stream_url, oyun, baslik = streamlink_yayin_ve_epg_cek(url)
            canli_mi = bool(stream_url)
            aktif_link = stream_url if canli_mi else OFFLINE_VIDEO
            gorunen_ad = f"🟢 {temel_ad}" if canli_mi else f"🔴 {temel_ad}"
            
            kick_veriler.append({
                "canli": canli_mi,
                "tvg_id": tvg_id,
                "temel_ad": temel_ad,
                "gorunen_ad": gorunen_ad,
                "logo_url": logo_url,
                "aktif_link": aktif_link,
                "oyun": oyun,
                "baslik": baslik
            })

kick_veriler.sort(key=lambda x: x["canli"], reverse=True)

for k in kick_veriler:
    kick_m3u_satirlar.append(
        f'#EXTINF:-1 tvg-id="{k["tvg_id"]}" tvg-name="{k["gorunen_ad"]}" tvg-logo="{k["logo_url"]}" group-title="Kick",{k["gorunen_ad"]}\n'
        f'{k["aktif_link"]}'
    )
    epg_kanallar.append(f'  <channel id="{k["tvg_id"]}">\n    <display-name>{html.escape(k["temel_ad"])}</display-name>\n  </channel>')
    epg_programlar.append(
        f'  <programme start="{start_str}" stop="{stop_str}" channel="{k["tvg_id"]}">\n'
        f'    <title lang="tr">{html.escape(k["oyun"])}</title>\n'
        f'    <desc lang="tr">{html.escape(k["baslik"])}</desc>\n'
        f'  </programme>'
    )

# 3. TWITCH KANALLARI (Canli olanlar uste siralanir)
twitch_veriler = []
if os.path.exists("twitch_kanallar.txt"):
    with open("twitch_kanallar.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            slug = url.rstrip("/").split("/")[-1].lower()
            tvg_id = f"twitch.{slug}"
            temel_ad = slug.capitalize()
            
            logo_url = avatar_bul(slug, "twitch")
            stream_url, oyun, baslik = streamlink_yayin_ve_epg_cek(url)
            canli_mi = bool(stream_url)
            aktif_link = stream_url if canli_mi else OFFLINE_VIDEO
            gorunen_ad = f"🟢 {temel_ad}" if canli_mi else f"🔴 {temel_ad}"
            
            twitch_veriler.append({
                "canli": canli_mi,
                "tvg_id": tvg_id,
                "temel_ad": temel_ad,
                "gorunen_ad": gorunen_ad,
                "logo_url": logo_url,
                "aktif_link": aktif_link,
                "oyun": oyun,
                "baslik": baslik
            })

twitch_veriler.sort(key=lambda x: x["canli"], reverse=True)

for t in twitch_veriler:
    twitch_m3u_satirlar.append(
        f'#EXTINF:-1 tvg-id="{t["tvg_id"]}" tvg-name="{t["gorunen_ad"]}" tvg-logo="{t["logo_url"]}" group-title="Twitch",{t["gorunen_ad"]}\n'
        f'{t["aktif_link"]}'
    )
    epg_kanallar.append(f'  <channel id="{t["tvg_id"]}">\n    <display-name>{html.escape(t["temel_ad"])}</display-name>\n  </channel>')
    epg_programlar.append(
        f'  <programme start="{start_str}" stop="{stop_str}" channel="{t["tvg_id"]}">\n'
        f'    <title lang="tr">{html.escape(t["oyun"])}</title>\n'
        f'    <desc lang="tr">{html.escape(t["baslik"])}</desc>\n'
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

# 4. TASARRUFLU TV-EPG.XML.GZ OLUSTUR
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

for yt_satir in yt_m3u_satirlar:
    m = re.search(r'tvg-id="([^"]+)"', yt_satir)
    if m and m.group(1).strip():
        hedef_tv_idler.add(m.group(1).strip())

if hedef_tv_idler:
    epg_tasarruf_suz(hedef_tv_idler)

# 5. BIRLESIK TR-TV.M3U DOSYASI
tum_liste = ['#EXTM3U x-tvg-url="https://tr-tv.merihfiliz.workers.dev/kick-epg.xml,https://tr-tv.merihfiliz.workers.dev/tv-epg.xml.gz"']
tum_liste.extend(tv_satirlar)
tum_liste.extend(yt_m3u_satirlar)
tum_liste.extend(kick_m3u_satirlar[1:])
tum_liste.extend(twitch_m3u_satirlar)

with open("tr-tv.m3u", "w", encoding="utf-8") as full_m3u:
    full_m3u.write("\n".join(tum_liste) + "\n")
