# 📺 Türkçe Canlı TV & Kick Yayıncıları M3U Listesi

Bu depo, Türkiye'deki ulusal, haber, spor, belgesel, müzik ve çocuk kanallarının yanı sıra **Türkiye'nin en popüler 48 Kick yayıncısını** tek bir çatı altında toplayan tam otomatik **M3U** oynatma listesini barındırır.

> 🤖 **Tam Otonom Sistem:** GitHub Actions altyapısı sayesinde Kick yayın akışları her 2 saatte bir otomatik olarak yenilenir; yayında olan yayıncıların canlı 720p akışı eklenirken, çevrimdışı olanlar için özel **Stream Offline** ekranı devreye girer.

---

## 📸 TV Ekranından Görüntüler

Listedeki kanalların ve EPG rehberinin **OwnTV** üzerindeki canlı görünümü:

| Kanal & Arayüz Görünümü 1 | Kanal & Arayüz Görünümü 2 |
| :---: | :---: |
| ![TV Ekran Görüntüsü 1](screenshots/tv-check-20261204-175905.png) | ![TV Ekran Görüntüsü 2](screenshots/tv-check-20261204-175755.png) |

---

## 🚀 Nasıl Kullanılır?

### 1. Tek Link ile Tam Kurulum (M3U + Otomatik Çift EPG)
Kullandığınız IPTV oynatıcısında **Yeni Oynatma Listesi Ekle (M3U URL)** bölümüne aşağıdaki bağlantıyı yapıştırmanız yeterlidir. **Ulusal TV yayın akışı ve Kick oyun rehberi M3U dosyasının içine gömülü olduğu için ayrıca EPG linki girmenize gerek yoktur:**

```text
https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/tr-tv.m3u
```

*(İsteğe Bağlı: Sadece Kick yayıncılarını ayrı bir liste olarak eklemek isterseniz `kick.m3u` dosyasını da kullanabilirsiniz.)*

### 2. Manuel EPG Kaynakları (Otomatik Çekmeyen Oynatıcılar İçin)
Kullandığınız oynatıcı M3U içindeki gömülü EPG adreslerini otomatik tanımazsa, **EPG Kaynağı (XMLTV)** bölümüne aşağıdaki iki adresi manuel olarak ekleyebilirsiniz:

* **Türkiye TV Yayın Akışı:**
  ```text
  https://www.open-epg.com/files/turkey.xml
  ```
* **Kick Canlı Oyun & Yayın Başlığı Rehberi:**
  ```text
  https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/kick-epg.xml
  ```

---

## 📱 Önerilen Oynatıcı: OwnTV (Android TV / Google TV)

Bu listeyi en verimli ve reklamsız şekilde deneyimlemek için açık kaynaklı **[OwnTV](https://github.com/ahXN00/OwnTV)** uygulamasını tercih edebilirsiniz. Çift oynatıcı motoru (ExoPlayer + libmpv), hızlı kanal geçişleri ve telefondan QR/PIN ile kolay M3U + EPG ekleme özelliğiyle tam uyumludur.

* **Doğrudan Son Sürüm APK İndirme:** [OwnTV.apk İndir](https://github.com)
* **Downloader Uygulaması Kodu (Android TV / Fire TV):** `4308278`

---

## 📋 Kanal ve Yayıncı Listesi

| Kategori | İçerik |
| :--- | :--- |
| ⭐ **Favoriler & Ulusal** | TRT 1, ATV, Kanal D, Show TV, Star TV, NOW TV, TV8, TV8.5, Beyaz TV, Teve2, 360 TV, TLC, DMAX, CNBC-e, Tabii TV, FX, Film Screen, Sinema 1, Cine 1 TV, Life TV |
| 🟢 **Kick (48 Yayıncı)** | Elraenn, Jahrein, RRaenee, Eray, wtcN, Hype, Ebonivon, Rammus53, PurpleBixi, Elwind, Kendine Müzisyen, Mithrain, Zeon, Chips, Nemesis, Cordiseps, TolunayÖren, OMEREDIC, Limon, Pqueen, Anna Deniz, Miafitz, Miraç, Ata Doğan, Kemal Can Parlak, Grimnax, Togi, Holmes, Kafalar, Orkun Işıtmak, PintiPanda, EasterGamers, Teneke Kafalar, Levo, Naruto, HolyPhoenix, Closer, Armut, Thaldrin, Nyx, Berk Rip Tepe, Unlost, Enes Batur, Reynmen, Testo Taylan, Tuna Tavus, Barış G, Mezarcı |
| ▶️ **YouTube Canlı** | Koza TV |
| 📰 **Haber** | NTV, CNN Türk, Habertürk TV, A Haber, TRT Haber, Sözcü TV, Halk TV, TGRT Haber, Ülke TV, 24 TV, Ekotürk, DHA, İlke TV, Kanal 3, TİVİ6 |
| ⚽ **Spor** | TRT Spor, TRT Spor Yıldız, A Spor, HT Spor, Eurosport 1 Türkiye, FB TV, TJK TV, Briç ve Satranç TV |
| 🌍 **Belgesel & Yaşam** | TRT Belgesel, Çiftçi TV, Edessa TV, Kanal 15, Kay TV, Mercan TV, Tempo TV, Vuslat TV, Sat 7 Türk |
| 🎵 **Müzik** | TRT Müzik, Power TV, PowerTürk TV, PowerTürk Akustik, PowerTürk Slow, PowerTürk Taptaze, Power Dance, Power Love, Dream Türk, Kral Pop, NR1, NR1 Aşk, NR1 Damar, NR1 Dance, NR1 Fashion One, KN Music TV |
| 🧸 **Çocuk** | TRT Çocuk, Cartoon Network, Minika Çocuk, Minika Go, Spacetoon Türkiye, Disney Jr, BabyTV Türkiye |

---

## ✨ Öne Çıkan Teknik Özellikler
- **Canlı Oyun EPG Rehberi (`kick-epg.xml`):** Kick yayıncılarının o an hangi oyunu oynadığını (örn. *Grand Theft Auto V*, *Just Chatting*) ve yayın başlığını tıpkı TV programı gibi ekranda gösterir.
- **Otomatik Profil Avatarları:** Tüm yayıncıların güncel Kick profil fotoğrafları otomatik olarak çekilir ve tanımlanır.
- **Akıllı Offline Ekranı:** Yayında olmayan yayıncılar için siyah ekran yerine HLS uyumlu özel **Stream Offline** yayını devreye girer.
- **Geniş Uyumluluk:** OwnTV başta olmak üzere VLC, TiviMate, IPTV Smarters, Televizo ve Kodi gibi tüm M3U destekli oynatıcılarla çalışır.

> **Not:** Bu listedeki yayın akışları yalnızca internet üzerinden halka açık olarak sunulan ücretsiz kaynaklardan derlenmiştir.
