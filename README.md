# 📺 Türkçe Canlı TV, Kick & Twitch Yayıncıları M3U Listesi

Bu depo, Türkiye'deki ulusal, haber, spor, belgesel, müzik ve çocuk kanallarının yanı sıra **YouTube canlı yayınlarını**, **48 popüler Kick yayıncısını** ve **40 popüler Twitch yayıncısını** tek bir çatı altında toplayan tam otomatik **M3U & Çift EPG** sistemini barındırır.

> 🤖 **Tam Otonom Sistem (15 Dakikada Bir Güncel):** GitHub Actions altyapısı sayesinde YouTube, Kick ve Twitch yayın akışları **her 15 dakikada bir** otomatik olarak taranır. O an canlı yayında olan yayıncılar **`🟢` ikonuyla kategorinin en üstüne** sıralanırken, çevrimdışı olanlar **`🔴` ikonuyla** alta alınır ve özel **Stream Offline** yayını devreye girer.

---

## 📸 TV Ekranından Görüntüler

Listedeki kanalların ve EPG rehberinin **OwnTV** üzerindeki canlı görünümü:

| Kanal & Arayüz Görünümü 1 | Kanal & Arayüz Görünümü 2 |
| :---: | :---: |
| ![TV Ekran Görüntüsü 1](screenshots/tv-check-20261204-175905.png) | ![TV Ekran Görüntüsü 2](screenshots/tv-check-20261204-175755.png) |

---

## 🚀 Nasıl Kullanılır?

### 1. Tek Link ile Tam Kurulum (M3U + Otomatik Çift EPG)
Kullandığınız IPTV oynatıcısında **Yeni Oynatma Listesi Ekle (M3U URL)** bölümüne aşağıdaki bağlantıyı yapıştırmanız yeterlidir. **Tasarruflu TV EPG rehberi ve Kick/Twitch canlı oyun rehberi M3U dosyasının içine gömülü olduğu için ayrıca EPG linki girmenize gerek yoktur:**

    https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/tr-tv.m3u

*(İsteğe Bağlı: Sadece Kick yayıncılarını ayrı bir liste olarak eklemek isterseniz `kick.m3u` dosyasını da kullanabilirsiniz.)*

### 2. Manuel EPG Kaynakları (Otomatik Çekmeyen Oynatıcılar İçin)
Kullandığınız oynatıcı M3U içindeki gömülü EPG adreslerini otomatik tanımazsa, **EPG Kaynağı (XMLTV)** bölümüne aşağıdaki iki adresi manuel olarak ekleyebilirsiniz:

**Tasarruflu Türkiye TV Yayın Akışı (Sıkıştırılmış):**
    https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/tv-epg.xml.gz

**Kick & Twitch Canlı Oyun & Yayın Başlığı Rehberi:**
    https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/kick-epg.xml

---

## 📱 Önerilen Oynatıcı: OwnTV (Android TV / Google TV)

Bu listeyi en verimli ve reklamsız şekilde deneyimlemek için açık kaynaklı **[OwnTV](https://github.com/ahXN00/OwnTV)** uygulamasını tercih edebilirsiniz. Çift oynatıcı motoru (ExoPlayer + libmpv), hızlı kanal geçişleri ve telefondan QR/PIN ile kolay M3U + EPG ekleme özelliğiyle tam uyumludur.

* **Doğrudan Son Sürüm APK İndirme:** [OwnTV GitHub Releases](https://github.com/ahXN00/OwnTV/releases)
* **Downloader Uygulaması Kodu (Android TV / Fire TV):** `4308278`

---

## 📋 Kanal ve Yayıncı Listesi

| Kategori | İçerik |
| :--- | :--- |
| ⭐ **Favoriler & Ulusal** | TRT 1, ATV, Kanal D, Show TV, Star TV, NOW TV, TV8, TV8.5, Beyaz TV, Teve2, 360 TV, TLC, DMAX, CNBC-e, Tabii TV, FX, Film Screen, Sinema 1, Cine 1 TV, Life TV, WPT Prime, Poker Night |
| 🟢 **Kick (48 Yayıncı)** | Jahrein, RRaenee, Eray, wtcN, Hype, Ebonivon, Rammus53, PurpleBixi, Elwind, Kendine Müzisyen, Mithrain, Zeon, Chips, Nemesis, Cordiseps, Tolunay Ören, OMEREDIC, Limon, Pqueen, Anna Deniz, Miafitz, Miraç, Ata Doğan, Kemal Can Parlak, Grimnax, Togi, Holmes, Kafalar, Orkun Işıtmak, PintiPanda, EasterGamers, Teneke Kafalar, Levo, Naruto, HolyPhoenix, Closer, Armut, Thaldrin, Nyx, Berk Rip Tepe, Unlost, Enes Batur, Reynmen, Testo Taylan, Tuna Tavus, Barış G, Mezarcı, Cansu Padre |
| 🟣 **Twitch (40 Yayıncı)** | Elraenn, Toqtir, Videoyun, Zade, Swaggybark, Güven, Panky, Fedupsamania, Alper Biçen, BBT, Bilal Hancı, Atakan Özyurt, Fatih Yasin, Turgut Uç, NoobStar, Kabus, YahelJr, DomenicoWaccoo, Poinemaia, Pwnage, Serboz, Se7en, Zeitzquin, Wootvl, NoBK, Canko, Saniye, Hugola, Porçay, Kaansflix, Oğuz Sasi, Burak Oyunda, Tamer Yeşildağ, AgunZagun, Lehamam, CarryPotter, Roket Adam, CSNaber, Tunca Arslan, Dost Kayaoğlu |
| ▶️ **YouTube Canlı** | Koza TV |
| 📰 **Haber** | NTV, CNN Türk, Habertürk TV, A Haber, TRT Haber, Sözcü TV, Halk TV, TGRT Haber, Ülke TV, 24 TV, Ekotürk, DHA, İlke TV, Kanal 3, TİVİ6 |
| ⚽ **Spor** | TRT Spor, TRT Spor Yıldız, A Spor, HT Spor, Eurosport 1 Türkiye, FB TV, TJK TV, Briç ve Satranç TV |
| 🌍 **Belgesel & Yaşam** | TRT Belgesel, Çiftçi TV, Edessa TV, Kanal 15, Kay TV, Mercan TV, Tempo TV, Vuslat TV, Sat 7 Türk |
| 🎵 **Müzik** | TRT Müzik, Power TV, PowerTürk TV, PowerTürk Akustik, PowerTürk Slow, PowerTürk Taptaze, Power Dance, Power Love, Dream Türk, Kral Pop, NR1, NR1 Aşk, NR1 Damar, NR1 Dance, NR1 Fashion One, KN Music TV |
| 🧸 **Çocuk** | TRT Çocuk, Cartoon Network, Minika Çocuk, Minika Go, Spacetoon Türkiye, Disney Jr, BabyTV Türkiye |

---

## ✨ Öne Çıkan Teknik Özellikler
- **Akıllı Canlı Sıralama (`🟢` / `🔴`):** O an yayında olan Kick ve Twitch yayıncıları otomatik olarak kategorilerinin en üst sırasına taşınır; çevrimdışı kanallar alta dizilir.
- **Canlı Oyun EPG Rehberi (`kick-epg.xml`):** Hem Kick hem Twitch yayıncılarının o an hangi oyunu oynadığını (örn. *Grand Theft Auto VI*, *Knight Online*, *Just Chatting*) ve yayın başlığını tıpkı TV programı gibi ekranda gösterir.
- **Tasarruflu TV EPG (`tv-epg.xml.gz`):** Birden fazla EPG kaynağından yalnızca listedeki TV kanallarına ait program verilerini süzerek sıkıştırır; yüksek hızda yüklenir ve M3U içindeki özel kanal logolarını ezmez.
- **Otomatik Profil Avatarları:** Tüm Kick ve Twitch yayıncılarının güncel profil fotoğrafları otomatik olarak çekilir ve önbelleğe (`avatars.json`) kaydedilir.
- **Akıllı Offline Ekranı:** Yayında olmayan yayıncılar için siyah ekran veya hata mesajı yerine ExoPlayer uyumlu özel **Stream Offline** (`offline.m3u8`) yayını devreye girer.
- **Geniş Uyumluluk:** OwnTV başta olmak üzere VLC, TiviMate, IPTV Smarters, Televizo ve Kodi gibi tüm M3U destekli oynatıcılarla çalışır.

> **Not:** Bu listedeki yayın akışları yalnızca internet üzerinden halka açık olarak sunulan ücretsiz kaynaklardan derlenmiştir.
