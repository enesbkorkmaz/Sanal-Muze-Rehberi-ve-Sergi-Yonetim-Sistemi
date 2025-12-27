# 🏛️ Sanal Müze Rehberi ve Sergi Yönetim Sistemi

**Takım:** KEYCODE
**Ders:** Yapısal Programlama

Bu proje, Python programlama dilini ve yapısal programlama mantığını pekiştirmek amacıyla geliştirilmiş, konsol tabanlı (CLI) interaktif bir **Sanal Müze Simülasyonudur.**

##  Proje Hakkında
Bu sistem, ziyaretçilerin terminal üzerinden sanal bir müzeyi gezebilmelerine olanak tanırken, müze yöneticilerine de eser ve etkinlikleri yönetebilecekleri bir panel sunar.

**Kişisel Not:** Bu proje, Python'un temellerini (sözlükler, listeler, döngüler ve fonksiyonlar) anlamamda ve algoritma kurma yeteneğimi geliştirmemde önemli bir adım olmuştur.

##  Özellikler

### Ziyaretçi Modülü
* ** Sanal Tur:** ASCII karakterleri ile çizilmiş kat planları üzerinde (Zemin ve 1. Kat) interaktif gezinti.
* ** Sergiler:** Tablolar, heykeller, savaş aletleri ve hazineler gibi farklı kategorilerde eser inceleme.
* ** Etkinlikler:** Müzedeki eğitim ve söyleşilere kayıt olabilme.
* ** Yorum Sistemi:** Ziyaretçi defterine yorum ve favori eser bırakabilme.

###  Yönetici Modülü (Admin)
* ** Güvenli Giriş:** `getpass` kütüphanesi ile gizli şifre girişi.
* ** İçerik Yönetimi:** Yeni eser ekleme, silme ve güncelleme.
* ** Kullanıcı Yönetimi:** Yeni yönetici atama ve yetkilendirme (Genel Yönetici vs. Alt Yönetici).
* ** Etkinlik Yönetimi:** Yeni etkinlik oluşturma ve katılımcı listelerini görüntüleme.

##  Teknik Detaylar
* **Dil:** Python 3.x
* **Veri Yapısı:** Veritabanı kullanılmamış; veriler çalışma zamanında `list` ve `dictionary` (JSON benzeri) yapılarında tutulmuştur.
* **Kullanılan Kütüphaneler:**
    * `os`: İşletim sistemine göre ekran temizleme (`cls`/`clear`) işlemleri için.
    * `time`: Kullanıcı deneyimini iyileştiren bekleme süreleri için.
    * `getpass`: Şifre güvenliği için.
    * `textwrap`: Uzun metinlerin konsolda düzgün görünmesi için.


*Bu proje eğitim amaçlı geliştirilmiştir.*
