"""
Servis Modeli Karar Aracı (BGP 215 - Bulut Bilişim ve Yapay Zekâ)
Öğrenci: Selim Bera Elvan

Bu modül, bulut servis modellerinin (IaaS, DaaS, PaaS, FaaS, SaaS)
sorumluluk matrisini okur, müşterinin yönettiği katman sayılarını hesaplar,
grafik üretir ve kullanıcı gereksinimlerine göre en uygun servis modelini önerir.
"""

from pathlib import Path
import argparse
import json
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


def senaryolari_test_et() -> pd.DataFrame:
    """
    3 gerçek hayat senaryosunu (okul web sitesi, mobil oyun, muhasebe programı)
    karar fonksiyonu ile test eder ve sonuçları DataFrame olarak döndürür.
    """
    senaryolar = [
        {
            "Senaryo": "Okul Web Sitesi",
            "Aciklama": "Özel duyuru ve ders programı sitesi geliştirilecek; sunucu bakımı istenmiyor.",
            "Hazir_Uygulama_Yeterli": False,
            "Sunucu_Yonetmek_Ister_Mi": False,
            "Olay_Tabanli_Mi": False,
            "Sanal_Masaustu_Gerekli_Mi": False,
        },
        {
            "Senaryo": "Mobil Oyun (Çok Oyunculu Backend)",
            "Aciklama": "Özel işletim sistemi ve ağ ayarları gerektiren yüksek performanslı oyun sunucusu.",
            "Hazir_Uygulama_Yeterli": False,
            "Sunucu_Yonetmek_Ister_Mi": True,
            "Olay_Tabanli_Mi": False,
            "Sanal_Masaustu_Gerekli_Mi": False,
        },
        {
            "Senaryo": "Muhasebe Programı (KOBİ)",
            "Aciklama": "Fatura ve gelir-gider takibi için hazır bulut yazılımı doğrudan kullanılacak.",
            "Hazir_Uygulama_Yeterli": True,
            "Sunucu_Yonetmek_Ister_Mi": False,
            "Olay_Tabanli_Mi": False,
            "Sanal_Masaustu_Gerekli_Mi": False,
        },
    ]

    satirlar = []
    for s in senaryolar:
        sonuc = servis_modeli_oner(
            hazir_uygulama_yeterli=s["Hazir_Uygulama_Yeterli"],
            sunucu_yonetmek_ister_mi=s["Sunucu_Yonetmek_Ister_Mi"],
            olay_tabanli_mi=s["Olay_Tabanli_Mi"],
            sanal_masaustu_gerekli_mi=s["Sanal_Masaustu_Gerekli_Mi"],
        )
        satirlar.append(
            {
                "Senaryo": s["Senaryo"],
                "Hazir_Uygulama": "Evet" if s["Hazir_Uygulama_Yeterli"] else "Hayır",
                "Sunucu_Yonetimi": "Evet" if s["Sunucu_Yonetmek_Ister_Mi"] else "Hayır",
                "Onerilen_Model": sonuc["onerilen_model"],
                "Gerekce": sonuc["gerekce"],
            }
        )

    return pd.DataFrame(satirlar)


def ciktilari_kaydet(
    ozet_df: pd.DataFrame,
    senaryo_df: pd.DataFrame,
    cikti_dizini: Path = CIKTI_DIZINI,
) -> dict:
    """Analiz ve senaryo sonuçlarını CSV, JSON, Markdown ve PNG olarak kaydeder."""
    cikti_dizini.mkdir(parents=True, exist_ok=True)

    ozet_csv = cikti_dizini / "musteri_katman_ozeti.csv"
    grafik_png = cikti_dizini / "musteri_katman_grafigi.png"
    senaryo_csv = cikti_dizini / "senaryo_sonuclari.csv"
    senaryo_json = cikti_dizini / "senaryo_sonuclari.json"
    senaryo_md = cikti_dizini / "senaryo_sonuclari.md"

    ozet_df.to_csv(ozet_csv, index=False, encoding="utf-8-sig")
    katman_grafigi_ciz(ozet_df, grafik_png)
    senaryo_df.to_csv(senaryo_csv, index=False, encoding="utf-8-sig")

    with open(senaryo_json, "w", encoding="utf-8") as f:
        json.dump(
            senaryo_df.to_dict(orient="records"),
            f,
            ensure_ascii=False,
            indent=2,
        )

    md_satirlari = [
        "# 3 Gerçek Senaryo Test Sonuçları\n",
        "| Senaryo | Hazır Uygulama Yeterli mi? | Sunucu Yönetmek İster mi? | Önerilen Model | Gerekçe |",
        "|---|---|---|---|---|",
    ]
    for _, row in senaryo_df.iterrows():
        md_satirlari.append(
            f"| {row['Senaryo']} | {row['Hazir_Uygulama']} | {row['Sunucu_Yonetimi']} "
            f"| **{row['Onerilen_Model']}** | {row['Gerekce']} |"
        )
    senaryo_md.write_text("\n".join(md_satirlari) + "\n", encoding="utf-8")

    return {
        "ozet_csv": ozet_csv,
        "grafik_png": grafik_png,
        "senaryo_csv": senaryo_csv,
        "senaryo_json": senaryo_json,
        "senaryo_md": senaryo_md,
    }


def interaktif_soru_sor() -> None:
    """Kullanıcıdan komut satırında evet/hayır cevapları alarak servis modeli önerir."""
    print("\n--- İnteraktif Bulut Servis Modeli Karar Aracı ---")

    def evet_mi(soru: str) -> bool:
        cevap = input(f"{soru} (e/h): ").strip().lower()
        return cevap in ("e", "evet", "y", "yes")

    sanal_masaustu = evet_mi("Kullanıcılara uzaktan sanal masaüstü ortamı mı gerekiyor?")
    hazir_uygulama = evet_mi("Hazır bir bulut uygulaması ihtiyacınızı karşılıyor mu?")
    sunucu_yonetimi = evet_mi("İşletim sistemi ve sunucuyu kendiniz yönetmek ister misiniz?")
    olay_tabanli = evet_mi("Sadece olay tetiklendiğinde çalışan kısa fonksiyonlar mı yazacaksınız?")

    sonuc = servis_modeli_oner(
        hazir_uygulama_yeterli=hazir_uygulama,
        sunucu_yonetmek_ister_mi=sunucu_yonetimi,
        olay_tabanli_mi=olay_tabanli,
        sanal_masaustu_gerekli_mi=sanal_masaustu,
    )
    print(f"\nÖnerilen Model: {sonuc['onerilen_model']}")
    print(f"Gerekçe: {sonuc['gerekce']}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Bulut Servis Modeli Karar Aracı")
    parser.add_argument(
        "--interaktif",
        action="store_true",
        help="Komut satırından soru-cevap modunu başlatır.",
    )
    args = parser.parse_args()

    matris_df = matrisi_oku()
    ozet_df = musteri_katmanlarini_hesapla(matris_df)
    senaryo_df = senaryolari_test_et()
    dosyalar = ciktilari_kaydet(ozet_df, senaryo_df)

    print("=== Müşteri Sorumluluk Özeti ===")
    print(ozet_df[["Model", "Musteri_Katman_Sayisi", "Paylasimli_Katman_Sayisi", "Musteri_Yonetilenler"]].to_string(index=False))

    print("\n=== 3 Gerçek Senaryo Test Sonuçları ===")
    print(senaryo_df[["Senaryo", "Hazir_Uygulama", "Sunucu_Yonetimi", "Onerilen_Model"]].to_string(index=False))

    print("\n=== Üretilen Çıktı Dosyaları ===")
    for anahtar, yol in dosyalar.items():
        print(f"- {anahtar}: {yol.name}")

    if args.interaktif:
        interaktif_soru_sor()


if __name__ == "__main__":
    main()

