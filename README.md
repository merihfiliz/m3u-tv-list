# 📺 Türkçe Canlı TV M3U Listesi

Bu depo, Türkiye'deki ulusal, haber, spor, belgesel, müzik ve çocuk kanallarını tek bir çatı altında toplayan kişisel **M3U** oynatma listesini barındırır.

> 🔄 **Güncelleme Notu:** Liste düzenli olarak kontrol edilmekte olup, bozulan yayın akışları yenilenir ve **isteğe göre yeni kanallar eklenerek güncellenir.**

---

## 📸 TV Ekranından Görüntüler

Listedeki kanalların ve EPG rehberinin **OwnTV** üzerindeki canlı görünümü:

| Kanal & Arayüz Görünümü 1 | Kanal & Arayüz Görünümü 2 |
| :---: | :---: |
| ![TV Ekran Görüntüsü 1](GORSEL_1_LINKINI_BURAYA_YAPISTIR) | ![TV Ekran Görüntüsü 2](GORSEL_2_LINKINI_BURAYA_YAPISTIR) |

---

## 🚀 Nasıl Kullanılır?

### 1. Oynatma Listesi (M3U)
1. Depo içerisindeki `.m3u` dosyasına tıklayın.
2. Sağ üst köşede bulunan **Raw** butonuna basın.
3. Açılan sayfanın adres çubuğundaki bağlantıyı (`https://githubusercontent.com...`) kopyalayın.
4. Kullandığınız IPTV oynatıcısında **Yeni Oynatma Listesi Ekle (M3U URL)** bölümüne yapıştırın.

### 2. Yayın Akışı Rehberi (EPG)
Program bilgilerini ve yayın akışını görebilmek için oynatıcınızın **EPG Kaynağı (XMLTV)** bölümüne aşağıdaki adresi ekleyin:
```text
https://open-epg.com
```

---

## 📱 Önerilen Oynatıcı: OwnTV (Android TV / Google TV)

Bu listeyi en verimli ve reklamsız şekilde deneyimlemek için açık kaynaklı **[OwnTV](https://github.com/ahXN00/OwnTV)** uygulamasını tercih edebilirsiniz. Çift oynatıcı motoru (ExoPlayer + libmpv), hızlı kanal geçişleri ve telefondan QR/PIN ile kolay M3U + EPG ekleme özelliğiyle tam uyumludur.

* **Doğrudan Son Sürüm APK İndirme:** [OwnTV.apk İndir](https://github.com)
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
