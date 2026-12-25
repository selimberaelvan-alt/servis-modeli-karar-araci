"""Akış şemasını matplotlib ile PNG olarak çizen yardımcı betik."""

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

CIKTI = Path(__file__).resolve().parent / "akis_semasi.png"


def kutu(ax, x, y, w, h, metin, renk="#EFF6FF", kenar="#2563EB", yazi_renk="#1E293B", kalin=False):
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.12,rounding_size=0.18",
        facecolor=renk,
        edgecolor=kenar,
        linewidth=1.8,
    )
    ax.add_patch(patch)
    ax.text(
        x,
        y,
        metin,
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold" if kalin else "normal",
        color=yazi_renk,
    )


def ok(ax, x1, y1, x2, y2, etiket=""):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="->", color="#475569", lw=1.6),
    )
    if etiket:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(
            mx + 0.12,
            my + 0.08,
            etiket,
            fontsize=8.5,
            fontweight="bold",
            color="#334155",
            ha="left",
            va="center",
        )


def main():
    fig, ax = plt.subplots(figsize=(11, 13))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 15.2)
    ax.axis("off")

    ax.text(
        6,
        14.75,
        "Servis Modeli Karar Aracı — Program Akış Şeması",
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color="#0F172A",
    )

    # Üst akış (Veri okuma ve analiz)
    kutu(ax, 4.2, 13.8, 2.2, 0.65, "BAŞLA", "#DCFCE7", "#16A34A", "#14532D", kalin=True)
    kutu(ax, 4.2, 12.6, 5.2, 0.8, "CSV Matrisini Oku\n(data/servis_modelleri_matrisi.csv)")
    kutu(ax, 4.2, 11.3, 5.2, 0.8, "Müşteri & Paylaşımlı Katman Sayılarını Hesapla\n(pandas)")
    kutu(ax, 4.2, 10.0, 5.2, 0.8, "Yığılmış Çubuk Grafik Üret\n(outputs/musteri_katman_grafigi.png)")

    ok(ax, 4.2, 13.35, 4.2, 13.12)
    ok(ax, 4.2, 12.08, 4.2, 11.82)
    ok(ax, 4.2, 10.78, 4.2, 10.52)
    ok(ax, 4.2, 9.48, 4.2, 9.12)

    # Karar ağacı
    kutu(ax, 4.2, 8.6, 4.4, 0.8, "1. Sanal masaüstü gerekli mi?", "#FEF3C7", "#D97706", "#78350F", kalin=True)
    kutu(ax, 9.6, 8.6, 2.8, 0.75, "Öneri: DaaS", "#DBEAFE", "#1D4ED8", "#1E3A8A", kalin=True)
    ok(ax, 6.52, 8.6, 8.08, 8.6, "Evet")

    kutu(ax, 4.2, 7.2, 4.4, 0.8, "2. Hazır uygulama yeterli mi?", "#FEF3C7", "#D97706", "#78350F", kalin=True)
    kutu(ax, 9.6, 7.2, 2.8, 0.75, "Öneri: SaaS", "#DBEAFE", "#1D4ED8", "#1E3A8A", kalin=True)
    ok(ax, 4.2, 8.08, 4.2, 7.72, "Hayır")
    ok(ax, 6.52, 7.2, 8.08, 7.2, "Evet")

    kutu(ax, 4.2, 5.8, 4.4, 0.8, "3. Sunucu / OS yönetmek ister mi?", "#FEF3C7", "#D97706", "#78350F", kalin=True)
    kutu(ax, 9.6, 5.8, 2.8, 0.75, "Öneri: IaaS", "#DBEAFE", "#1D4ED8", "#1E3A8A", kalin=True)
    ok(ax, 4.2, 6.68, 4.2, 6.32, "Hayır")
    ok(ax, 6.52, 5.8, 8.08, 5.8, "Evet")

    kutu(ax, 4.2, 4.4, 4.4, 0.8, "4. Olay tabanlı kısa fonksiyon mu?", "#FEF3C7", "#D97706", "#78350F", kalin=True)
    kutu(ax, 9.6, 4.4, 2.8, 0.75, "Öneri: FaaS", "#DBEAFE", "#1D4ED8", "#1E3A8A", kalin=True)
    ok(ax, 4.2, 5.28, 4.2, 4.92, "Hayır")
    ok(ax, 6.52, 4.4, 8.08, 4.4, "Evet")

    kutu(ax, 4.2, 3.1, 3.4, 0.75, "Öneri: PaaS", "#DBEAFE", "#1D4ED8", "#1E3A8A", kalin=True)
    ok(ax, 4.2, 3.88, 4.2, 3.6, "Hayır")

    # Alt akış (Test ve çıktı kaydı)
    kutu(
        ax,
        6.0,
        1.85,
        8.6,
        0.8,
        "3 Gerçek Senaryoyu Test Et & Çıktıları Kaydet (outputs/)\n(musteri_katman_ozeti.csv, senaryo_sonuclari.csv / .json / .md)",
        "#F3E8FF",
        "#7C3AED",
        "#4C1D95",
    )
    ok(ax, 4.2, 2.6, 4.8, 2.38)
    ok(ax, 9.6, 3.9, 8.4, 2.38)

    kutu(ax, 6.0, 0.65, 2.2, 0.65, "BİTİŞ", "#FEE2E2", "#DC2626", "#7F1D1D", kalin=True)
    ok(ax, 6.0, 1.33, 6.0, 1.1)

    plt.tight_layout()
    plt.savefig(CIKTI, dpi=160, facecolor="white")
    plt.close(fig)
    print(f"Akış şeması kaydedildi: {CIKTI}")


if __name__ == "__main__":
    main()
