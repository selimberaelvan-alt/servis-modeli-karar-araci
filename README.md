# Servis Modeli Karar Aracı (IaaS / PaaS / SaaS / FaaS / DaaS)

**Ders:** BGP 215(2) — Bulut Bilişim ve Yapay Zekâ (2026–2027 Güz)  
**Öğrenci:** Selim Bera Elvan  
**Konu No:** 1 — Servis Modeli Karar Aracı  

---

## 1. Problem Tanımı

Bulut bilişimde **IaaS, DaaS, PaaS, FaaS (sunucusuz)** ve **SaaS** modelleri arasında seçim yaparken en kritik soru *"Hangi katmanı müşteri, hangisini bulut sağlayıcı yönetir?"* sorusudur. Yanlış model seçimi gereksiz yönetim yüküne (ör. basit bir muhasebe ihtiyacı için IaaS kurmak) veya yetersiz kontrole (ör. özel ağ/OS ayarı gereken bir oyun sunucusunu SaaS ile çözmeye çalışmak) yol açar.

Bu proje:
1. 5 bulut servis modeli × 6 temel katman (*Uygulama, Veri, İşletim Sistemi, Sunucu, Depolama, Ağ*) sorumluluk matrisini CSV olarak tanımlar.
2. Python (`pandas` + `matplotlib`) ile her modelde müşterinin yönettiği (tam + paylaşımlı) katman sayısını hesaplar ve grafik üretir.
3. Kullanıcının gereksinimlerine göre uygun servis modelini öneren bir karar fonksiyonu sunar ve bunu **3 gerçek hayat senaryosu** ile test ederek tüm sonuçları `outputs/` klasörüne kaydeder.

---

## 2. Veri Kaynağı ve Referanslar

Matris, bulut bilişimde standart kabul edilen **Paylaşımlı Sorumluluk Modeli (Shared Responsibility Model)** tanımlarına dayanılarak `data/servis_modelleri_matrisi.csv` dosyasında yapılandırılmıştır.

- **NIST SP 800-145 — The NIST Definition of Cloud Computing:** https://csrc.nist.gov/publications/detail/sp/800-145/final *(Erişim tarihi: 24.12.2026)*
- **Microsoft Azure — Shared Responsibility in the Cloud:** https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility *(Erişim tarihi: 24.12.2026)*
- **AWS — Shared Responsibility Model:** https://aws.amazon.com/compliance/shared-responsibility-model/ *(Erişim tarihi: 24.12.2026)*

---

## 3. Proje Yapısı

```text
servis-modeli-karar-araci/
├── data/
│   └── servis_modelleri_matrisi.csv    # 5 model × 6 katman sorumluluk matrisi
├── docs/
│   ├── akis_semasi.png                 # Program akış şeması (PNG)
│   ├── akis_semasi.mmd                 # Akış şeması (Mermaid kaynağı)
│   └── akis_semasi_ciz.py              # Akış şemasını üreten yardımcı betik
├── outputs/
│   ├── musteri_katman_ozeti.csv        # Model bazlı katman sayıları özeti
│   ├── musteri_katman_grafigi.png      # Müşteri katman sayısı yığılmış çubuk grafiği
│   ├── senaryo_sonuclari.csv           # 3 gerçek senaryo test tablosu (CSV)
│   ├── senaryo_sonuclari.json          # 3 gerçek senaryo test tablosu (JSON)
│   └── senaryo_sonuclari.md            # 3 gerçek senaryo test tablosu (Markdown)
├── servis_modeli_araci.py              # Ana Python programı
├── requirements.txt                    # Python bağımlılıkları
├── NOTLAR.md                           # Geliştirme ve hata ayıklama notları
└── README.md                           # Proje dokümantasyonu
```

---

## 4. Kurulum ve Çalıştırma Adımları

```bash
# 1. Depoyu klonlayın
git clone https://github.com/selimberaelvan-alt/servis-modeli-karar-araci.git
cd servis-modeli-karar-araci

# 2. Gerekli kütüphaneleri kurun
pip install -r requirements.txt

# 3. Programı çalıştırın (analiz + grafik + 3 senaryo çıktısı üretir)
python servis_modeli_araci.py

# 4. (Opsiyonel) Komut satırından canlı soru-cevap modunu başlatın
python servis_modeli_araci.py --interaktif
```

---

## 5. Sonuçlar ve Görseller

### 5.1. Müşterinin Yönettiği Katman Sayıları

| Model | Tam Müşteri Katmanı | Paylaşımlı Katman | Sağlayıcı Katmanı | Müşterinin Yönettikleri | Paylaşımlı Olanlar |
|---|---:|---:|---:|---|---|
| **IaaS** | 3 | 0 | 3 | Uygulama, Veri, İşletim Sistemi | - |
| **DaaS** | 2 | 1 | 3 | Uygulama, Veri | İşletim Sistemi |
| **PaaS** | 2 | 0 | 4 | Uygulama, Veri | - |
| **FaaS** | 1 | 1 | 4 | Veri | Uygulama (yalnızca fonksiyon kodu) |
| **SaaS** | 1 | 0 | 5 | Veri | - |

![Müşteri Katman Grafiği](outputs/musteri_katman_grafigi.png)

### 5.2. 3 Gerçek Senaryo Test Tablosu

| Senaryo | Hazır Uygulama Yeterli mi? | Sunucu Yönetmek İster mi? | Önerilen Model | Gerekçe |
|---|---|---|---|---|
| **Okul Web Sitesi** | Hayır | Hayır | **PaaS** | Özel uygulama geliştirilecek ancak sunucu ve işletim sistemi yönetimi istenmediği için PaaS en verimli seçimdir. |
| **Mobil Oyun (Çok Oyunculu Backend)** | Hayır | Evet | **IaaS** | İşletim sistemi, özel ağ veya sunucu düzeyinde tam kontrol gerektiği için IaaS önerilir. |
| **Muhasebe Programı (KOBİ)** | Evet | Hayır | **SaaS** | Hazır bir yazılım ihtiyacı doğrudan karşıladığı için kurulum ve bakım yükü olmayan SaaS tercih edilmelidir. |

### 5.3. Program Akış Şeması

![Program Akış Şeması](docs/akis_semasi.png)

---

## 6. Sınırlılıklar

1. **Statik Kural Tabanlı Karar:** Karar fonksiyonu sabit `if/else` dallarına dayanır; gerçek projelerde aynı anda birden fazla modelin birlikte kullanıldığı hibrit mimarileri (ör. IaaS + SaaS) otomatik olarak birleştirmez.
2. **Maliyet ve Trafik Faktörü Eksikliği:** Model önerisi teknik yönetim tercihine göre yapılır; istek sayısı, bütçe sınırı ve ücretsiz katman limitleri hesaba katılmamıştır.
3. **Yasal Uyumluluk ve Veri Yerleşimi (KVKK):** Verinin yurt içinde barındırılması veya sektörel regülasyonlar (bankacılık, sağlık) karar parametreleri arasında yer almamaktadır.
4. **Ekip Yetkinliği:** Kurumun DevOps/sistem yönetimi deneyimi modele dahil edilmemiştir; teoride IaaS uygun görünse bile teknik ekibi olmayan bir kurumda PaaS daha sağlıklı olabilir.

---

## 7. Bonus: Public / Private / Hybrid Bulut Ayrımı (3 Örnek)

Bulut **servis modelleri** (IaaS, PaaS, SaaS...) *"ne kadarını kim yönetir?"* sorusunu yanıtlarken, bulut **dağıtım modelleri** (*Public, Private, Hybrid*) *"altyapı kime ait ve nerede barındırılıyor?"* sorusunu yanıtlar:

| Dağıtım Modeli | Kısa Tanım | Avantaj / Risk | Gerçek Hayat Örneği |
|---|---|---|---|
| **Public Cloud (Genel Bulut)** | Donanım kaynakları bulut sağlayıcıya aittir ve internet üzerinden birden fazla müşteriyle paylaşılır (AWS, Azure, Google Cloud). | İlk yatırım maliyeti sıfıra yakındır ve hızlı ölçeklenir; ancak paylaşımlı ortamda yapılandırma hatalarına dikkat edilmelidir. | **Örnek 1 — E-Ticaret Girişimi:** Kampanya dönemlerinde (ör. Kasım indirimleri) trafiği 10 katına çıkan bir mağaza, AWS/Azure üzerinde otomatik ölçeklenen genel bulut sunucuları kullanır. |
| **Private Cloud (Özel Bulut)** | Altyapı yalnızca tek bir kuruma tahsis edilmiştir; kurumun kendi veri merkezinde veya izole bir ortamda çalışır. | Veri güvenliği, mevzuat uyumu ve tam kontrol sağlar; ancak kurulum ve bakım maliyeti yüksektir. | **Örnek 2 — Banka veya Savunma Sanayii Kurumu:** Müşteri finansal verilerini ve gizli kayıtları KVKK/BDDK kuralları gereği tamamen kendi izole veri merkezindeki özel bulutta tutar. |
| **Hybrid Cloud (Hibrit Bulut)** | Public ve Private bulutun birlikte çalışmasıdır; hassas veriler özel bulutta kalırken yüksek işlem veya esneklik gerektiren iş yükleri genel buluta taşınır. | Güvenlik ile esnekliği dengeler; ancak iki ortam arası ağ bağlantısı ve kimlik yönetimi daha karmaşıktır. | **Örnek 3 — Özel Hastane Zinciri:** Hasta tıbbi kayıtlarını kendi özel bulutunda (Private) saklarken, randevu web sitesi ve mobil uygulamasını yüksek erişilebilirlik için genel bulutta (Public) çalıştırır. |
