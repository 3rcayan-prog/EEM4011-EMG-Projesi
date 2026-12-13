# =============================================================================
# EEM4011 - Sekil 2: RMS zarfi ve esik  ->  sekiller/Figure_2.pdf
# Colab'da, df_tum ve zarf hesabini yapan hucrelerden SONRA calistirin.
# Notebook'unuzun 6. hucresindeki grafik, dergi olcusune gore duzeltildi:
#   - PNG 100 dpi yerine VEKTOR PDF (BSPC kilavuzu: vektor cizim EPS veya PDF)
#   - tek sutun genisligi 88 mm, 8 pt yazi, gomulu yazi tipi (pdf.fonttype 42)
#   - eksen adlari ve birimleri yazili, baslik SEKIL ICINDE YOK (altyaziya tasindi)
#   - Turkce etiketler Ingilizceye cevrildi (makale Ingilizce)
#   - figtext ile konan veri/lisans notu kaldirildi: o bilgi makalenin Data
#     bolumunde ve beyanlarda duruyor, sekil icinde tekrarlanmaz
# Sekli bu betik cizer; sekil yapay zekaya urettirilmez. Kod sohbete dergi
# olcusune gore duzelttirildi; Elsevier kurali geregi Methods'ta aracin adi,
# surumu ve gelistiricisi beyan edilir (HAFTA 5-A).
# =============================================================================
import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

plt.rcParams.update({'font.size': 8, 'font.family': 'serif',
                     'pdf.fonttype': 42, 'axes.linewidth': 0.6})

# --- Gosterilecek kisi: TEST tarafindan biri olmali (egitimde olan kisi gosterilmez) ---
KISI = test_kisiler[0]            # 5. bolmenin test kisilerinden ilki
g = df_tum[df_tum["kisi"] == KISI]

# Esik: YALNIZ egitim kisilerinin dinlenme ornekleri (metindeki tau ile ayni)
eg = df_tum[~df_tum["kisi"].isin(test_kisiler)]
d = eg.loc[eg["class"] == 1, "zarf"]
tau = d.mean() + 3 * d.std()

t = g["time"].to_numpy() / 1000.0          # saniye

fig, ax = plt.subplots(2, 1, sharex=True, figsize=(88 / 25.4, 70 / 25.4),
                       gridspec_kw={'height_ratios': [2, 1]})
ax[0].plot(t, g["zarf"].to_numpy(), lw=0.5, color='#2a78d6')
ax[0].axhline(tau, color='#c0392b', ls='--', lw=0.8)
ax[0].set_ylabel('RMS envelope (a.u.)')
ax[0].spines[['top', 'right']].set_visible(False)

ax[1].plot(t, g["class"].to_numpy(), lw=0.5, color='0.25')
ax[1].set_ylabel('Label')
ax[1].set_xlabel('Time (s)')
ax[1].set_yticks([0, 1, 4, 7])
ax[1].spines[['top', 'right']].set_visible(False)

fig.tight_layout(pad=0.4)
os.makedirs('sekiller', exist_ok=True)
fig.savefig('sekiller/Figure_2.pdf')
print('sekiller/Figure_2.pdf: tamam  | gosterilen kisi:', KISI, '| tau =', round(float(tau), 4))
