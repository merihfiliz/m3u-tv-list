# 📺 Ücretsiz Türkçe Canlı TV, Kick & Twitch Yayıncıları IPTV M3U Listesi (2026 Güncel)

Bu açık kaynaklı depo; **Türkiye ulusal TV kanalları, haber, spor, sinema, belgesel, müzik ve çocuk kanallarının** yanı sıra **YouTube canlı yayınlarını**, **48 popüler Türk Kick yayıncısını** ve **40 popüler Türk Twitch yayıncısını** tek bir oynatma listesinde birleştiren, **10 dakikada bir otomatik güncellenen ücretsiz IPTV M3U ve EPG** sistemidir.

> 🤖 **Tam Otonom & Kesintisiz Sistem (Her 10 Dakikada Bir Güncel):** GitHub Actions ve otomatik zamanlayıcı altyapısı sayesinde YouTube, Kick ve Twitch yayın akışları **her 10 dakikada bir** taranır. O an canlı yayında olan yayıncılar **`🟢` ikonuyla kategorinin en üstüne** sıralanırken, çevrimdışı olanlar **`🔴` ikonuyla** alta alınır ve siyah ekran yerine özel **Stream Offline** yayını devreye girer.

---

## 📸 Android TV & Google TV Ekran Görüntüleri

Listedeki canlı TV kanallarının, Kick/Twitch yayıncı avatarlarının ve çift EPG yayın rehberinin **OwnTV** üzerindeki canlı görünümü:

| Kanal & Arayüz Görünümü 1 | Kanal & Arayüz Görünümü 2 |
| :---: | :---: |
| ![Türkçe IPTV M3U OwnTV Görünümü 1](screenshots/tv-check-20261204-175905.png) | ![Türkçe IPTV M3U OwnTV Görünümü 2](screenshots/tv-check-20261204-175755.png) |

---

## 🚀 Nasıl Kullanılır? (Ücretsiz IPTV M3U & EPG Kurulumu)

### 1. Tek Link ile Otomatik Kurulum (M3U + Çift EPG Gömülü)
Kullandığınız IPTV oynatıcısında **Yeni Oynatma Listesi Ekle (M3U URL / Uzaktan Liste)** bölümüne aşağıdaki bağlantıyı yapıştırmanız yeterlidir. **Türkiye TV yayın akışı (XMLTV) ve Kick/Twitch canlı oyun rehberi M3U dosyasının içine gömülü olduğu için ayrıca EPG adresi girmenize gerek yoktur:**

    https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/tr-tv.m3u

*(İsteğe Bağlı: Sadece Kick yayıncılarını ayrı bir liste olarak eklemek isterseniz `kick.m3u` dosyasını da kullanabilirsiniz.)*

### 2. Manuel XMLTV EPG Kaynakları (Otomatik Tanımayan Oynatıcılar İçin)
Kullandığınız uygulama M3U içindeki gömülü EPG etiketini (`x-tvg-url`) otomatik okumazsa, **EPG Kaynağı (XMLTV URL)** bölümüne aşağıdaki iki bağlantıyı manuel olarak ekleyebilirsiniz:

* **Tasarruflu Türkiye TV Yayın Akışı Rehberi (Gzip Sıkıştırmalı XMLTV):**
  ```text
  https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/tv-epg.xml.gz
  ```
* **Kick & Twitch Canlı Oyun Kategorisi ve Yayın Başlığı EPG Rehberi:**
  ```text
  https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/kick-epg.xml
  ```

---

## 📱 Önerilen Reklamsız IPTV Oynatıcı: OwnTV (Android TV / Google TV / Fire TV)

Bu ücretsiz M3U listesini en akıcı, reklamsız ve tam uyumlu şekilde izlemek için açık kaynaklı **[OwnTV](https://github.com/ahXN00/OwnTV)** uygulamasını öneririz. Çift oynatıcı motoru (**ExoPlayer + libmpv**), hızlı kanal geçişleri ve telefondan QR/PIN ile kolay M3U + EPG yükleme özellikleriyle sorunsuz çalışır.

* **Doğrudan Son Sürüm APK İndirme:** [OwnTV GitHub Releases](https://github.com/ahXN00/OwnTV/releases)
* **Downloader Uygulaması Kodu (Android TV / Google TV):** `4308278`
* **Önerilen Oynatıcı Ayarları:** Uygulama ayarlarından *"Uygulama başlangıcında yayın listesini güncelle"* seçeneğini aktif etmeniz ve EPG yenileme süresini **1 saat** yapmanız önerilir. Canlı yayınlarda anlık sıralama değişimlerini görmek için menüden **"Yayın Listesini Yenile"** butonunu kullanabilirsiniz.

---

## 📋 Güncel Kanal ve Canlı Yayıncı Listesi

| Kategori | Kanallar & Yayıncılar |
| :--- | :--- |
| ⭐ **Favoriler & Ulusal TV** | TRT 1, ATV, Kanal D, Show TV, Star TV, NOW TV, TV8, TV8.5, Beyaz TV, Teve2, 360 TV, TLC, DMAX, CNBC-e, Tabii TV, FX, Film Screen, Sinema 1, Cine 1 TV, Life TV, WPT Prime, Poker Night |
| 🟢 **Kick Türkiye (48 Yayıncı)** | RRaenee, Eray, wtcN, Ebonivon, Rammus53, Mithrain, Zeon, Tolunay Ören, Miafitz, Levo, Closer, Cansu Padre, Jahrein, Hype, PurpleBixi, Elwind, Kendine Müzisyen, Chips, Nemesis, Cordiseps, OMEREDIC, Limon, Pqueen, Anna Deniz, Miraç, Ata Doğan, Kemal Can Parlak, Grimnax, Togi, Holmes, Kafalar, Orkun Işıtmak, PintiPanda, EasterGamers, Teneke Kafalar, Naruto, HolyPhoenix, Armut, Thaldrin, Nyx, Berk Rip Tepe, Unlost, Enes Batur, Reynmen, Testo Taylan, Tuna Tavus, Barış G, Mezarcı |
| 🟣 **Twitch Türkiye (40 Yayıncı)** | Elraenn, Toqtir, Videoyun, Zade, Swaggybark, Güven, Panky, Fedupsamania, Alper Biçen, BBT, Bilal Hancı, Atakan Özyurt, Fatih Yasin, Turgut Uç, NoobStar, Kabus, YahelJr, DomenicoWaccoo, Poinemaia, Pwnage, Serboz, Se7en, Zeitzquin, Wootvl, NoBK, Canko, Saniye, Hugola, Porçay, Kaansflix, Oğuz Sasi, Burak Oyunda, Tamer Yeşildağ, AgunZagun, Lehamam, CarryPotter, Roket Adam, CSNaber, Tunca Arslan, Dost Kayaoğlu |
| ▶️ **YouTube Canlı Yayınlar** | Koza TV |
| 📰 **Haber Kanalları** | NTV, CNN Türk, Habertürk TV, A Haber, TRT Haber, Sözcü TV, Halk TV, TGRT Haber, Ülke TV, 24 TV, Ekotürk, DHA, İlke TV, Kanal 3, TİVİ6 |
| ⚽ **Spor Kanalları** | TRT Spor, TRT Spor Yıldız, A Spor, HT Spor, Eurosport 1 Türkiye, FB TV, TJK TV, Briç ve Satranç TV |
| 🌍 **Belgesel & Yaşam** | TRT Belgesel, Çiftçi TV, Edessa TV, Kanal 15, Kay TV, Mercan TV, Tempo TV, Vuslat TV, Sat 7 Türk |
| 🎵 **Müzik Kanalları** | TRT Müzik, Power TV, PowerTürk TV, PowerTürk Akustik, PowerTürk Slow, PowerTürk Taptaze, Power Dance, Power Love, Dream Türk, Kral Pop, NR1, NR1 Aşk, NR1 Damar, NR1 Dance, NR1 Fashion One, KN Music TV |
| 🧸 **Çocuk Kanalları** | TRT Çocuk, Cartoon Network, Minika Çocuk, Minika Go, Spacetoon Türkiye, Disney Jr, BabyTV Türkiye |

---

## ✨ Öne Çıkan Teknik Özellikler
- **Canlı Yayın Öncelikli Sıralama (`🟢` / `🔴`):** Her 10 dakikada bir yapılan otomatik kontrollerde yayını açık olan Kick ve Twitch yayıncıları **`🟢`** işaretiyle kategorilerinin en üstüne taşınır; çevrimdışı kanallar **`🔴`** işaretiyle alta sıralanır.
- **Gerçek Zamanlı Oyun & Yayın Başlığı EPG (`kick-epg.xml`):** Kick ve Twitch yayıncılarının o an oynadıkları oyunu (örn. *Grand Theft Auto VI*, *Fortnite*, *Knight Online*, *VALORANT*, *Just Chatting*) ve yayın başlığını saat başı yuvarlanmış TV rehberi formatında gösterir.
- **Hızlı & Tasarruflu TV EPG (`tv-epg.xml.gz`):** Çoklu XMLTV kaynaklarından yalnızca listedeki kanallara ait program akışını süzüp Gzip ile sıkıştırır; düşük bellekli Android TV cihazlarda bile saniyeler içinde yüklenir ve özel M3U kanal logolarını ezmez.
- **Otomatik Profil Avatarları (`avatars.json`):** Tüm Kick ve Twitch yayıncılarının güncel profil resimleri otomatik olarak çekilir ve önbelleğe alınır.
- **ExoPlayer Uyumlu Offline Yayını (`offline.m3u8`):** Yayını kapalı olan yayıncılara tıklandığında hata vermek yerine özel **Stream Offline** HLS yayını oynatılır.
- **Geniş Cihaz & Uygulama Desteği:** OwnTV, TiviMate, IPTV Smarters Pro, Televizo, OTT Navigator, VLC Media Player ve Kodi ile %100 uyumludur.

---

### 🔍 Etiketler / Anahtar Kelimeler
`türkçe iptv m3u` · `ücretsiz iptv listesi 2026` · `türk tv kanalları m3u` · `kick canlı yayın m3u` · `twitch türk yayıncılar m3u` · `türkiye epg xmltv` · `owntv m3u listesi` · `android tv ücretsiz canlı tv` · `ulusal kanallar m3u8` · `canlı yayın m3u playlist`

> **Yasal Uyarı / Not:** Bu depodaki oynatma listeleri yalnızca internet üzerinde herkesin erişimine açık olarak sunulan ücretsiz ve yasal yayın akışlarını indekslemektedir; sunucularımızda herhangi bir video içeriği barındırılmamaktadır.
