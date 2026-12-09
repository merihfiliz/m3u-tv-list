# 📺 Ücretsiz Türkçe Canlı TV, Kick & Twitch Yayıncıları IPTV M3U Listesi (2026 Güncel)

Bu açık kaynaklı depo; **Türkiye ulusal TV kanalları, haber, spor, sinema, belgesel, müzik ve çocuk kanallarının** yanı sıra **YouTube canlı yayınlarını**, **106 popüler Türk Kick yayıncısını** ve **8 Türk Twitch yayıncısını** tek bir oynatma listesinde birleştiren, **10 dakikada bir otomatik güncellenen ücretsiz IPTV M3U ve EPG** sistemidir.

> 🤖 **Tam Otonom & Kesintisiz Sistem (Her 10 Dakikada Bir Güncel):** GitHub Actions ve otomatik zamanlayıcı altyapısı sayesinde YouTube, Kick ve Twitch yayın akışları **her 10 dakikada bir** taranır. O an canlı yayında olan yayıncılar **`🟢` ikonuyla kategorinin en üstüne** sıralanırken, çevrimdışı olanlar **`🔴` ikonuyla** alta alınır ve siyah ekran yerine özel **1 saatlik kesintisiz Stream Offline** yayını devreye girer.

---

## 📸 Android TV & Google TV Ekran Görüntüleri

Listedeki favori TV kanallarının, canlı Kick/Twitch yayıncı avatarlarının ve çift EPG yayın rehberinin **OwnTV** üzerindeki görünümü:

| Favoriler & Ulusal Kanallar | Kick Canlı Yayıncılar & EPG |
| :---: | :---: |
| ![Favoriler Ekranı](screenshot/favoriler%20ekran%C4%B1.png) | ![Kick Ekranı](screenshot/kick%20ekran%C4%B1.png) |

---

## 🚀 Nasıl Kullanılır? (Ücretsiz IPTV M3U & EPG Kurulumu)

### 1. Tek Link ile Otomatik Kurulum (M3U + Çift EPG Gömülü)
Kullandığınız IPTV oynatıcısında **Yeni Oynatma Listesi Ekle (M3U URL / Uzaktan Liste)** bölümüne aşağıdaki bağlantıyı yapıştırmanız yeterlidir. **Türkiye TV yayın akışı (XMLTV) ve Kick/Twitch canlı oyun rehberi M3U dosyasının içine gömülü olduğu için ayrıca EPG adresi girmenize gerek yoktur:**

    https://tr-tv.merihfiliz.workers.dev/tr-tv.m3u

*(İsteğe Bağlı: Sadece Kick yayıncılarını ayrı bir liste olarak eklemek isterseniz `https://tr-tv.merihfiliz.workers.dev/kick.m3u` dosyasını da kullanabilirsiniz.)*

### 2. Manuel XMLTV EPG Kaynakları (Otomatik Tanımayan Oynatıcılar İçin)
Kullandığınız uygulama M3U içindeki gömülü EPG etiketini (`x-tvg-url`) otomatik okumazsa, **EPG Kaynağı (XMLTV URL)** bölümüne aşağıdaki iki bağlantıyı manuel olarak ekleyebilirsiniz:

**Türkiye TV Yayın Akışı Rehberi:**
  ```text
  https://tr-tv.merihfiliz.workers.dev/tv-epg.xml.gz
  ```
**Kick & Twitch Canlı Oyun Kategorisi ve Yayın Başlığı EPG Rehberi:**
  ```text
  https://tr-tv.merihfiliz.workers.dev/kick-epg.xml
  ```

---

## 📱 Önerilen Reklamsız IPTV Oynatıcı: OwnTV (Android TV / Google TV / Fire TV)

Bu ücretsiz M3U listesini en akıcı, reklamsız ve tam uyumlu şekilde izlemek için açık kaynaklı **[OwnTV](https://github.com/ahXN00/OwnTV)** uygulamasını öneririz. Çift oynatıcı motoru (**ExoPlayer + libmpv**), hızlı kanal geçişleri ve telefondan QR/PIN ile kolay M3U + EPG yükleme özellikleriyle sorunsuz çalışır.

* **Doğrudan Son Sürüm APK İndirme:** [OwnTV GitHub Releases](https://github.com/ahXN00/OwnTV/releases)
* **Downloader Uygulaması Kodu (Android TV / Google TV):** `4308278`

### ⚙️ Kurulum Sonrası Önerilen Otomatik Yenileme Ayarları
Canlı yayın açan yayıncıları ve güncel yayın akışını kaçırmamak için OwnTV ayarlarından aşağıdaki görsellerdeki gibi yapılandırma yapmanız önerilir:
1. **Kaynak M3U Ayarları:** Oynatma listenizin menüsüne girip **"Uygulama başlangıcında yayın listesini güncelle"** seçeneğini aktif edin (uygulama açıkken anlık kontrol için **"Yayın Listesini Yenile"** butonunu kullanabilirsiniz).
2. **EPG Otomatik Güncelleme:** EPG kaynak ayarlarından güncelleme sıklığını **1 saatte bir** olarak ayarlayın.

| Kaynak M3U Ayarları Menüsü | M3U Otomatik Yenileme | EPG Saatlik Yenileme |
| :---: | :---: | :---: |
| ![Kaynak M3U Ayarları](screenshot/kaynak%20m3u%20ayarlar%C4%B1%20men%C3%BCs%C3%BC.png) | ![M3U Otomatik Yenileme](screenshot/kaynak%20otomatik%20yenileme%20%C3%B6rne%C4%9Fi.png) | ![EPG Kaynak Yenileme](screenshot/epg%20kaynak%20yenileme%20%C3%B6rne%C4%9Fi.png) |

---

## 📋 Güncel Kanal ve Canlı Yayıncı Listesi

| Kategori | Kanallar & Yayıncılar |
| :--- | :--- |
| ⭐ **Favoriler & Ulusal TV** | TRT 1, ATV, Kanal D, Show TV, Star TV, NOW TV, TV8, TV8.5, Beyaz TV, Teve2, 360 TV, TLC, DMAX, CNBC-e, Tabii TV, FX, Film Screen, Sinema 1, Cine 1 TV, Life TV, WPT Prime, Poker Night |
| 🟢 **Kick Türkiye (106 Yayıncı)** | Jahrein, RRaenee, Eray, wtcN, Mithrain, Zeon, Tolunay Ören, Miafitz, Hype, Ebonivon, Rammus53, PurpleBixi, Elwind, Kendine Müzisyen, Closer *ve 72 popüler Türk yayıncı daha...* |
| 🟣 **Twitch Türkiye (8 Yayıncı)** | AOGofficial, xJogu, Mukmir, MDISEC, blackdesert_tr, CeLtasMUCORIA, turkogluu, BenMelodi |
| ▶️ **YouTube Canlı Yayınlar** | Koza TV |
| 📰 **Haber Kanalları** | NTV, CNN Türk, Habertürk TV, A Haber, TRT Haber, Sözcü TV, Halk TV, TGRT Haber, Ülke TV, 24 TV, TV100, Bloomberg HT, Ekotürk, DHA, İlke TV, Kanal 3, TİVİ6 |
| ⚽ **Spor Kanalları** | TRT Spor, TRT Spor Yıldız, A Spor, HT Spor, Eurosport 1 Türkiye, FB TV, TJK TV, Briç ve Satranç TV |
| 🌍 **Belgesel & Yaşam** | TRT Belgesel, Çiftçi TV, Edessa TV, Kanal 15, Kay TV, Mercan TV, Tempo TV, Vuslat TV, Sat 7 Türk |
| 🎵 **Müzik Kanalları** | TRT Müzik, Kral TV, Kral Pop, Power TV, PowerTürk TV, PowerTürk Akustik, PowerTürk Slow, PowerTürk Taptaze, Power Dance, Power Love, Dream Türk, NR1, NR1 Türk, NR1 Aşk, NR1 Damar, NR1 Dance, NR1 Fashion One, KN Music TV |
| 🧸 **Çocuk Kanalları** | TRT Çocuk, Cartoon Network, Minika Çocuk, Minika Go, Spacetoon Türkiye, Disney Jr, BabyTV Türkiye |

---

## ✨ Öne Çıkan Teknik Özellikler
- **Canlı Yayın Öncelikli Sıralama (`🟢` / `🔴`):** Yayında olan Kick/Twitch yayıncıları `🟢` ile üst sıraya, kapalılar `🔴` ile alta sıralanır (10 dk'da bir güncellenir).
- **Gerçek Zamanlı EPG (`kick-epg.xml` & `tv-epg.xml.gz`):** Yayın başlıklarını ve oyunları TV rehberi formatında sunar; Gzip sıkıştırmasıyla düşük bellekli Android TV'lerde hızlı çalışır.
- **Otomatik Profil Avatarları (`avatars.json`):** Yayıncıların güncel profil resimleri otomatik çekilerek önbelleklenir.
- **Kesintisiz Offline Yayını (`offline.m3u8`):** Kapalı yayıncılara tıklandığında siyah ekran yerine 1 saatlik döngülü "Stream Offline" akışı oynatılır.
- **Geniş Cihaz Desteği:** OwnTV, TiviMate, IPTV Smarters Pro, Televizo, OTT Navigator, VLC ve Kodi ile tam uyumludur.

---

### 🔍 Etiketler / Anahtar Kelimeler
`türkçe iptv m3u` · `ücretsiz iptv listesi 2026` · `türk tv kanalları m3u` · `canlı yayın m3u playlist`

> **Yasal Uyarı / Not:** Bu depodaki listeler yalnızca açık kaynaklı ücretsiz yayınları indeksler; sunucularda telifli içerik barındırılmaz.
