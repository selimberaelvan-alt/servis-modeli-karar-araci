"""
Servis Modeli Karar Aracı (BGP 215 - Bulut Bilişim ve Yapay Zekâ)
Öğrenci: Selim Bera Elvan

Bu modül, bulut servis modellerinin (IaaS, DaaS, PaaS, FaaS, SaaS)
sorumluluk matrisini okur, müşterinin yönettiği katman sayılarını hesaplar,
grafik üretir ve kullanıcı gereksinimlerine göre en uygun servis modelini önerir.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Sabit katman sütunları
KATMAN_SUTUNLARI = [
    "Uygulama",
    "Veri",
    "Isletim_Sistemi",
    "Sunucu",
    "Depolama",
    "Ag",
]

# Proje klasör yolları
PROJE_DIZINI = Path(__file__).resolve().parent
VERI_YOLU = PROJE_DIZINI / "data" / "servis_modelleri_matrisi.csv"
CIKTI_DIZINI = PROJE_DIZINI / "outputs"


def matrisi_oku(csv_yolu: Path = VERI_YOLU) -> pd.DataFrame:
    """'Kim neyi yönetir' sorumluluk matrisini CSV dosyasından okur."""
    if not csv_yolu.exists():
        raise FileNotFoundError(f"Matris dosyası bulunamadı: {csv_yolu}")
    return pd.read_csv(csv_yolu, encoding="utf-8")


def musteri_katmanlarini_hesapla(df: pd.DataFrame) -> pd.DataFrame:
    """
    Her servis modeli için müşterinin tam yönettiği, paylaşımlı yönettiği ve
    sağlayıcının yönettiği katman sayılarını hesaplar.
    """
    sonuclar = []

    for _, satir in df.iterrows():
        model = satir["Model"]
        musteri_katmanlari = []
        paylasimli_katmanlar = []
        saglayici_sayisi = 0

        for katman in KATMAN_SUTUNLARI:
            deger = str(satir[katman]).strip()
            if deger == "Müşteri":
                musteri_katmanlari.append(katman)
            elif deger == "Paylaşımlı":
                paylasimli_katmanlar.append(katman)
            else:
                saglayici_sayisi += 1

        sonuclar.append(
            {
                "Model": model,
                "Musteri_Katman_Sayisi": len(musteri_katmanlari),
                "Paylasimli_Katman_Sayisi": len(paylasimli_katmanlar),
                "Saglayici_Katman_Sayisi": saglayici_sayisi,
                "Toplam_Katman": len(KATMAN_SUTUNLARI),
                "Musteri_Yonetilenler": ", ".join(musteri_katmanlari) or "-",
                "Paylasimli_Olanlar": ", ".join(paylasimli_katmanlar) or "-",
            }
        )

    return pd.DataFrame(sonuclar)


def katman_grafigi_ciz(ozet_df: pd.DataFrame, cikti_yolu: Path) -> Path:
    """
    Her servis modelinde müşterinin yönettiği (tam + paylaşımlı) katman sayısını
    yığılmış çubuk grafik olarak çizer ve PNG dosyasına kaydeder.
    """
    cikti_yolu.parent.mkdir(parents=True, exist_ok=True)

    modeller = ozet_df["Model"]
    tam_musteri = ozet_df["Musteri_Katman_Sayisi"]
    paylasimli = ozet_df["Paylasimli_Katman_Sayisi"]

    fig, ax = plt.subplots(figsize=(9, 5.5))

    cubuk_tam = ax.bar(
        modeller,
        tam_musteri,
        color="#2563EB",
        label="Müşteri (Tam Yönetim)",
        width=0.55,
    )
    cubuk_paylasimli = ax.bar(
        modeller,
        paylasimli,
        bottom=tam_musteri,
        color="#F59E0B",
        label="Paylaşımlı Yönetim",
        width=0.55,
    )

    # Çubukların üzerine sayısal değerleri yaz
    for i, (tam, pay) in enumerate(zip(tam_musteri, paylasimli)):
        toplam = tam + pay
        etiket = f"{tam} tam" if pay == 0 else f"{tam} tam + {pay} pay."
        ax.text(
            i,
            toplam + 0.12,
            etiket,
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
            color="#1F2937",
        )

    ax.set_title(
        "Bulut Servis Modellerinde Müşterinin Yönettiği Katman Sayısı (Toplam 6 Katman)",
        fontsize=12,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Bulut Servis Modeli", fontsize=10.5)
    ax.set_ylabel("Katman Sayısı", fontsize=10.5)
    ax.set_ylim(0, 4.5)
    ax.grid(axis="y", linestyle="--", alpha=0.45)
    ax.set_axisbelow(True)
    ax.legend(frameon=True, loc="upper right")

    plt.tight_layout()
    plt.savefig(cikti_yolu, dpi=150)
    plt.close(fig)
    return cikti_yolu


def servis_modeli_oner(
    hazir_uygulama_yeterli: bool,
    sunucu_yonetmek_ister_mi: bool,
    olay_tabanli_mi: bool = False,
    sanal_masaustu_gerekli_mi: bool = False,
) -> dict:
    """
    Kullanıcının ihtiyaçlarına göre en uygun bulut servis modelini önerir.

    Parametreler:
        hazir_uygulama_yeterli: Hazır bir yazılım ihtiyacı karşılıyor mu?
        sunucu_yonetmek_ister_mi: İşletim sistemi ve sunucu kontrolü gerekiyor mu?
        olay_tabanli_mi: Kısa süreli, olay tetiklemeli fonksiyonlar mı çalışacak?
        sanal_masaustu_gerekli_mi: Uzaktan tam masaüstü ortamı mı gerekiyor?

    Dönüş:
        Önerilen model adını ve kısa gerekçesini içeren sözlük.
    """
    if sanal_masaustu_gerekli_mi:
        return {
            "onerilen_model": "DaaS",
            "gerekce": (
                "Kullanıcılara her yerden erişilebilen standart bir sanal masaüstü "
                "ortamı gerektiği için DaaS (Desktop as a Service) en uygun seçimdir."
            ),
        }

    if hazir_uygulama_yeterli:
        return {
            "onerilen_model": "SaaS",
            "gerekce": (
                "Hazır bir yazılım ihtiyacı doğrudan karşıladığı için kurulum ve "
                "bakım yükü olmayan SaaS (Software as a Service) tercih edilmelidir."
            ),
        }

    if sunucu_yonetmek_ister_mi:
        return {
            "onerilen_model": "IaaS",
            "gerekce": (
                "İşletim sistemi, özel ağ veya sunucu düzeyinde tam kontrol "
                "gerektiği için IaaS (Infrastructure as a Service) önerilir."
            ),
        }

    if olay_tabanli_mi:
        return {
            "onerilen_model": "FaaS",
            "gerekce": (
                "Sunucu yönetmeden yalnızca belirli olaylar tetiklendiğinde çalışan "
                "kod parçaları için FaaS (Function as a Service / Sunucusuz) uygundur."
            ),
        }

    return {
        "onerilen_model": "PaaS",
        "gerekce": (
            "Özel uygulama geliştirilecek ancak sunucu ve işletim sistemi yönetimi "
            "istenmediği için PaaS (Platform as a Service) en verimli seçimdir."
        ),
    }
