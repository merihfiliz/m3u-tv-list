import os
import time
import subprocess
import json
import re
import gzip
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
import html

try:
    from kickapi import KickAPI
    kick_api = KickAPI()
except Exception as e:
    print(f"⚠️ kickapi yüklenemedi: {e}")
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
    except Exception as e:
        print(f"⚠️ avatars.json okunamadı: {e}")
        avatars = {}

epg_kanallar = []
epg_programlar = []
kick_m3u_satirlar = ['#EXTM3U x-tvg-url="https://tr-tv.merihfiliz.workers.dev/kick-epg.xml"']
twitch_m3u_satirlar = []

now = datetime.now(timezone.utc)
saat_basi = now.replace(minute=0, second=0, microsecond=0)
start_str = saat_basi.strftime("%Y%m%d%H%M%S +0000")
stop_str = (saat_basi + timedelta(hours=2)).strftime("%Y%m%d%H%M%S +0000")


def avatar_bul(slug, platform="kick", ch_obj=None):
    cache_key = f"{platform}_{slug}"
    if cache_key in avatars and avatars[cache_key].startswith("http"):
        return avatars[cache_key]
    if slug in avatars and avatars[slug].startswith("http") and platform == "kick":
        return avatars[slug]

    if platform == "kick":
        try:
            ch = ch_obj if ch_obj else (kick_api.channel(slug) if kick_api else None)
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


def kick_api_yayin_ve_epg_cek(slug, deneme=2):
    """KickAPI içindeki CloudScraper ile doğrudan API v2 JSON verisinden playback_url çek."""
    if not kick_api:
        return None, "Çevrimdışı", "KickAPI yüklü değil.", None

    api_url = f"https://kick.com/api/v2/channels/{slug}"
    son_hata = None
    for i in range(deneme):
        try:
            resp = kick_api.scraper.get(api_url, timeout=15)
            if resp.status_code != 200:
                son_hata = f"HTTP {resp.status_code}"
                time.sleep(0.8)
                continue

            data = resp.json()
            stream = data.get("livestream")
            playback = data.get("playback_url")

            if stream and stream.get("is_live") and playback and str(playback).startswith("http"):
                oyun = "Canlı Yayın"
                cats = stream.get("categories") or []
                if cats and isinstance(cats, list):
                    oyun = cats[0].get("name") or "Canlı Yayın"

                baslik = stream.get("session_title") or "Canlı Yayın"
                return str(playback).strip(), str(oyun), str(baslik), None

            return None, "Çevrimdışı", "Yayıncı şu an yayında değil.", None
        except Exception as e:
            son_hata = str(e)[:80]
            time.sleep(1.0)
            continue

    return None, "Çevrimdışı", f"Bağlantı hatası: {son_hata or 'bilinmeyen'}", None


def streamlink_yayin_ve_epg_cek(url, deneme=2):
    """Twitch için Streamlink ile yayın URL'si + EPG bilgisi çek."""
    son_hata = None
    for i in range(deneme):
        try:
            raw = subprocess.check_output(
                ["streamlink", "--json", url, "720p60,720p,480p,best"],
                text=True,
                timeout=30,
                stderr=subprocess.DEVNULL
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
        except subprocess.TimeoutExpired:
            son_hata = f"zaman aşımı (deneme {i+1})"
            continue
        except Exception as e:
            son_hata = str(e)[:80]
            continue
    return None, "Çevrimdışı", f"Bağlantı hatası: {son_hata or 'bilinmeyen'}"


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
            print(f"⚠️ EPG Kaynak Hatası ({kaynak_url}): {str(e)[:100]}")

    xml_bytes = ET.tostring(yeni_root, encoding="utf-8", xml_declaration=True)
    with gzip.open("tv-epg.xml.gz", "wb") as gz_out:
        gz_out.write(xml_bytes)
    print(f"✅ Tasarruflu TV EPG oluşturuldu! Eşleşen kanal sayısı: {len(bulunan_kanallar)}")


def kanal_listesi_oku(dosya_yolu):
    """Bir .txt dosyasından name|url çiftlerini oku."""
    kanallar = []
    if not os.path.exists(dosya_yolu):
        return kanallar
    with open(dosya_yolu, "r", encoding="utf-8") as f:
        for line in f:
            if "|" not in line:
                continue
            name, url = [x.strip() for x in line.split("|", 1)]
            if url:
                kanallar.append((name, url))
    return kanallar


def kanal_tara(platform, slug, url):
    """Tek bir kanalı tara (ThreadPool içinde çağrılır)."""
    tvg_id = f"{platform}.{slug}"
    temel_ad = slug.capitalize()

    if platform == "kick":
        stream_url, oyun, baslik, ch_obj = kick_api_yayin_ve_epg_cek(slug)
        logo_url = avatar_bul(slug, platform, ch_obj=ch_obj)
    else:
        logo_url = avatar_bul(slug, platform)
        stream_url, oyun, baslik = streamlink_yayin_ve_epg_cek(url)

    canli_mi = bool(stream_url)
    aktif_link = stream_url if canli_mi else OFFLINE_VIDEO
    gorunen_ad = f"🟢 {temel_ad}" if canli_mi else f"🔴 {temel_ad}"
    return {
        "canli": canli_mi,
        "tvg_id": tvg_id,
        "temel_ad": temel_ad,
        "gorunen_ad": gorunen_ad,
        "logo_url": logo_url,
        "aktif_link": aktif_link,
        "oyun": oyun,
        "baslik": baslik,
    }


def platform_tara(platform, dosya_yolu):
    """Bir platformun tüm kanallarını ThreadPool ile tara."""
    kanallar = kanal_listesi_oku(dosya_yolu)
    if not kanallar:
        print(f"⚠️ {dosya_yolu} boş veya yok, atlanıyor.")
        return []

    worker_sayisi = 4 if platform == "kick" else 6
    print(f"🔍 {platform}: {len(kanallar)} kanal taranıyor ({worker_sayisi} paralel)...")
    sonuclar = []
    with ThreadPoolExecutor(max_workers=worker_sayisi) as ex:
        futures = {
            ex.submit(kanal_tara, platform, url.rstrip("/").split("/")[-1].lower(), url): (url)
            for _, url in kanallar
        }
        for future in as_completed(futures):
            try:
                sonuclar.append(future.result())
            except Exception as e:
                print(f"⚠️ Kanal taranamadı: {e}")

    # Canlı olanlar üste
    sonuclar.sort(key=lambda x: x["canli"], reverse=True)
    canli_say = sum(1 for s in sonuclar if s["canli"])
    print(f"✅ {platform}: {canli_say}/{len(sonuclar)} kanal canlı")
    return sonuclar
def m3u_satiri_ve_epg_ekle(veri, m3u_satirlar, epg_kanallar, epg_programlar, platform_adi):
    """Bir kanal verisini M3U ve EPG listelerine ekle."""
    for k in veri:
        m3u_satirlar.append(
            f'#EXTINF:-1 tvg-id="{k["tvg_id"]}" tvg-name="{k["gorunen_ad"]}" '
            f'tvg-logo="{k["logo_url"]}" group-title="{platform_adi}",{k["gorunen_ad"]}\n'
            f'{k["aktif_link"]}'
        )
        epg_kanallar.append(
            f'  <channel id="{k["tvg_id"]}">\n'
            f'    <display-name>{html.escape(k["temel_ad"])}</display-name>\n'
            f'  </channel>'
        )
        epg_programlar.append(
            f'  <programme start="{start_str}" stop="{stop_str}" channel="{k["tvg_id"]}">\n'
            f'    <title lang="tr">{html.escape(k["oyun"])}</title>\n'
            f'    <desc lang="tr">{html.escape(k["baslik"])}</desc>\n'
            f'  </programme>'
        )


# ============================================================
# 1. KICK KANALLARI
# ============================================================
kick_veriler = platform_tara("kick", "kick_kanallar.txt")
m3u_satiri_ve_epg_ekle(kick_veriler, kick_m3u_satirlar, epg_kanallar, epg_programlar, "Kick")

# ============================================================
# 2. TWITCH KANALLARI
# ============================================================
twitch_veriler = platform_tara("twitch", "twitch_kanallar.txt")
m3u_satiri_ve_epg_ekle(twitch_veriler, twitch_m3u_satirlar, epg_kanallar, epg_programlar, "Twitch")

# ============================================================
# 3. AVATAR CACHE KAYDET
# ============================================================
with open("avatars.json", "w", encoding="utf-8") as af:
    json.dump(avatars, af, ensure_ascii=False, indent=2)

# ============================================================
# 4. KICK M3U + EPG YAZ
# ============================================================
with open("kick.m3u", "w", encoding="utf-8") as km:
    km.write("\n".join(kick_m3u_satirlar) + "\n")

with open("kick-epg.xml", "w", encoding="utf-8") as xml_out:
    xml_out.write('<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="merihfiliz-kick-epg">\n')
    xml_out.write("\n".join(epg_kanallar) + "\n")
    xml_out.write("\n".join(epg_programlar) + "\n</tv>\n")

# ============================================================
# 5. TV KANALLARI OKU
# ============================================================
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

# ============================================================
# 6. TASARRUFLU TV EPG ÜRET
# ============================================================
if hedef_tv_idler:
    epg_tasarruf_suz(hedef_tv_idler)
else:
    print("⚠️ UYARI: tv-kanallar.m3u boş veya tvg-id yok, TV EPG üretilmedi!")

# ============================================================
# 7. BİRLEŞİK TR-TV.M3U YAZ
# ============================================================
tum_liste = [
    '#EXTM3U x-tvg-url="https://tr-tv.merihfiliz.workers.dev/kick-epg.xml,'
    'https://tr-tv.merihfiliz.workers.dev/tv-epg.xml.gz"'
]
tum_liste.extend(tv_satirlar)
tum_liste.extend(kick_m3u_satirlar[1:])
tum_liste.extend(twitch_m3u_satirlar)

with open("tr-tv.m3u", "w", encoding="utf-8") as full_m3u:
    full_m3u.write("\n".join(tum_liste) + "\n")

print(f"\n🎉 Bitti! Toplam M3U satırı: {len(tum_liste)}")
