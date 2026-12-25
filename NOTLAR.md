# Geliştirme Notları (NOTLAR.md)

**Öğrenci:** Selim Bera Elvan  
**Ders:** BGP 215(2) — Bulut Bilişim ve Yapay Zekâ  
**Proje:** Konu 1 — Servis Modeli Karar Aracı  

## Ne Denedim, Ne Yanlış Gitti, Nasıl Düzelttim?

1. **Python Ortamı Sorunu:** İlk başta terminalden doğrudan `python` komutunu çalıştırmayı denedim ancak Windows Store kısayolu devreye girdiği için "Python bulunamadı" hatası aldım. Sistemde kurulu olan Anaconda Python (`C:\Users\Selim\anaconda3\python.exe`) yolunu tespit ederek `pandas` ve `matplotlib` kütüphanelerini sorunsuz şekilde çalıştırdım.
2. **PaaS, FaaS ve DaaS Katman Ayrımı:** İlk hazırladığım taslak matriste yalnızca `Müşteri` ve `Sağlayıcı` değerlerini kullandığımda PaaS, FaaS ve DaaS modellerinin üçü de aynı katman sayısına (2) denk geliyordu ve aralarındaki fark grafikte anlaşılmıyordu. Bunu düzeltmek için matrise `Paylaşımlı` kategorisini ekledim (FaaS'ta uygulama yalnızca fonksiyon kodu düzeyinde paylaşımlı, DaaS'ta işletim sistemi imajı sağlayıcı ile paylaşımlı) ve grafiği yığılmış çubuk (stacked bar) olarak güncelledim.
3. **Türkçe Karakter ve Excel Uyumluluğu:** `pandas` ile ürettiğim CSV dosyalarını Windows'ta Excel ile açtığımda Türkçe karakterlerin (`ş, ğ, ı, ö, ü`) bozuk göründüğünü fark ettim. Çıktı kayıt aşamasında `encoding="utf-8-sig"` (UTF-8 BOM) kullanarak hem Python'da hem Excel'de karakterlerin düzgün görünmesini sağladım.
4. **Grafik Etiket Taşması:** Yığılmış çubuk grafikte Y ekseni üst sınırı otomatik bırakıldığında en yüksek çubuğun üzerindeki sayı etiketi üst çerçeveye çok yaklaşıyordu. `ax.set_ylim(0, 4.5)` ve yatay kesikli ızgara (`grid`) ekleyerek grafiği daha okunabilir hâle getirdim.
5. **Canlı Sunum İçin Esneklik:** Başlangıçta yalnızca 3 sabit senaryoyu test eden bir betik yazmıştım; ancak sunumda farklı bir kombinasyon sorulabileceğini düşünerek programa `--interaktif` komut satırı parametresi ekledim. Böylece hem otomatik dosya üretimi hem de canlı soru-cevap testi tek dosyadan yapılabilir duruma geldi.
