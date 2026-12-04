# 📺 Türkçe Canlı TV M3U Listesi

Bu depo, Türkiye'deki ulusal, haber, spor, belgesel, müzik ve çocuk kanallarını tek bir çatı altında toplayan kişisel **M3U** oynatma listesini barındırır.

> 🔄 **Güncelleme Notu:** Liste düzenli olarak kontrol edilmekte olup, bozulan yayın akışları yenilenir ve **isteğe göre yeni kanallar eklenerek güncellenir.**

---

## 📸 TV Ekranından Görüntüler

Listedeki kanalların ve EPG rehberinin **OwnTV** üzerindeki canlı görünümü:

| Kanal & Arayüz Görünümü 1 | Kanal & Arayüz Görünümü 2 |
| :---: | :---: |
| ![TV Ekran Görüntüsü 1](screenshots/tv-check-20261204-175905.png) | ![TV Ekran Görüntüsü 2](screenshots/tv-check-20261204-175755.png) |

---

## 🚀 Nasıl Kullanılır?

### 1. Oynatma Listesi (M3U)
Kullandığınız IPTV oynatıcısında **Yeni Oynatma Listesi Ekle (M3U URL)** bölümüne aşağıdaki bağlantıyı doğrudan yapıştırın:
```text
https://raw.githubusercontent.com/merihfiliz/m3u-tv-list/main/tr-tv.m3u
```

### 2. Yayın Akışı Rehberi (EPG)
Program bilgilerini ve yayın akışını görebilmek için oynatıcınızın **EPG Kaynağı (XMLTV)** bölümüne aşağıdaki adresi ekleyebilirsiniz:
```text
https://www.open-epg.com/files/turkey.xml
```

---

## 📱 Önerilen Oynatıcı: OwnTV (Android TV / Google TV)

Bu listeyi en verimli ve reklamsız şekilde deneyimlemek için açık kaynaklı **[OwnTV]([https://github.com](https://github.com/ahXN00/OwnTV))** uygulamasını tercih edebilirsiniz. Çift oynatıcı motoru (ExoPlayer + libmpv), hızlı kanal geçişleri ve telefondan QR/PIN ile kolay M3U + EPG ekleme özelliğiyle tam uyumludur.

* **Doğrudan Son Sürüm APK İndirme:** [OwnTV.apk İndir](sha256:9b57f77798eaf9248f61a268cde627b6ccfc4a46ad4c226a9545a56b57cadd60)
* **Downloader Uygulaması Kodu (Android TV / Fire TV):** `4308278`

---

## 📋 Kanal Listesi

| Kategori | Kanallar |
| :--- | :--- |
| ⭐ **Favoriler & Ulusal** | TRT 1, ATV, Kanal D, Show TV, Star TV, NOW TV, TV8, TV8.5, Beyaz TV, Teve2, 360 TV, TLC, DMAX, CNBC-e, Tabii TV, FX, Film Screen, Sinema 1, Cine 1 TV, Life TV |
| 📰 **Haber** | NTV, CNN Türk, Habertürk TV, A Haber, TRT Haber, Sözcü TV, Halk TV, TGRT Haber, Ülke TV, 24 TV, Ekotürk, DHA, İlke TV, Kanal 3, TİVİ6 |
| ⚽ **Spor** | TRT Spor, TRT Spor Yıldız, A Spor, HT Spor, Eurosport 1 Türkiye, FB TV, TJK TV, Briç ve Satranç TV |
| 🌍 **Belgesel & Yaşam** | TRT Belgesel, Çiftçi TV, Edessa TV, Kanal 15, Kay TV, Mercan TV, Tempo TV, Vuslat TV, Sat 7 Türk |
| 🎵 **Müzik** | TRT Müzik, Power TV, PowerTürk TV, PowerTürk Akustik, PowerTürk Slow, PowerTürk Taptaze, Power Dance, Power Love, Dream Türk, Kral Pop, NR1, NR1 Aşk, NR1 Damar, NR1 Dance, NR1 Fashion One, KN Music TV |
| 🧸 **Çocuk** | TRT Çocuk, Cartoon Network, Minika Çocuk, Minika Go, Spacetoon Türkiye, Disney Jr, BabyTV Türkiye |

---

## ✨ Teknik Özellikler
- **Kategorize Yapı:** Kanallar türlerine göre gruplandırılmıştır (`group-title`).
- **EPG & Logo Desteği:** Uyumlu oynatıcılar için `tvg-id` ve kanal logoları (`tvg-logo`) tanımlıdır.
- **Geniş Uyumluluk:** OwnTV başta olmak üzere VLC, TiviMate, IPTV Smarters, Televizo ve Kodi gibi tüm M3U destekli oynatıcılarla çalışır.

> **Not:** Bu listedeki yayın akışları yalnızca internet üzerinden halka açık olarak sunulan ücretsiz kaynaklardan derlenmiştir.
