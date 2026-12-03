# =============================================================================
# EEM4011 — Kişi bazlı sonuç üretimi (Colab'da TEK hücre olarak çalıştırın)
# Mevcut notebook'unuzun df_tum'u kurduğu hücrelerden SONRA çalıştırın.
# df_tum sütunları: kisi, channel1, zarf, class
#
# Ne üretir:
#   sonuclar.csv   -> her TEST KİŞİSİ için bir satır (36 satır): kisi, baseline, dummy, onerilen
#   veri_ozeti.csv -> veri.kayit, veri.kisi, veri.fs, veri.ornek, veri.dinlenme, veri.aktif, veri.isaretsiz
# Neden kişi bazlı: 5 katta eşleştirilmiş testin verebileceği en küçük p 0,0625'tir;
# her test kişisi için bir satır üretince n = 36 olur.
# =============================================================================
import numpy as np, pandas as pd
from sklearn.model_selection import GroupKFold

def f1(tah, ger):
    TP = np.sum(tah & ger); FP = np.sum(tah & ~ger); FN = np.sum(~tah & ger)
    return 2*TP / (2*TP + FP + FN) if (2*TP + FP + FN) else np.nan

gkf = GroupKFold(n_splits=5)
satirlar = []

for tr_idx, te_idx in gkf.split(df_tum, groups=df_tum["kisi"]):
    train_df = df_tum.iloc[tr_idx]
    test_df  = df_tum.iloc[te_idx]

    # Esikler YALNIZCA egitim kisilerinin dinlenme (class 1) orneklerinden
    d_rms  = train_df.loc[train_df["class"] == 1, "zarf"]
    esik   = d_rms.mean() + 3*d_rms.std()
    d_base = train_df.loc[train_df["class"] == 1, "channel1"]
    esik_b = d_base.mean() + 3*d_base.std()

    # Her test kisisi AYRI AYRI skorlanir -> bir satir
    for kisi, g in test_df.groupby("kisi", sort=True):
        m     = (g["class"] != 0).to_numpy()          # class 0 degerlendirme disi
        gercek = g["class"].between(2, 7).to_numpy()[m]
        satirlar.append({
            "kisi":      kisi,
            "baseline":  round(f1((g["channel1"] > esik_b).to_numpy()[m], gercek), 4),
            "dummy":     round(f1(np.ones(m.sum(), dtype=bool),            gercek), 4),
            "onerilen":  round(f1((g["zarf"]     > esik  ).to_numpy()[m],  gercek), 4),
        })

son = pd.DataFrame(satirlar).sort_values("kisi")
son.to_csv("sonuclar.csv", index=False)
print(son.to_string(index=False))
print("\nOrtalama +/- std (n = %d kisi)" % len(son))
for s in ["baseline", "dummy", "onerilen"]:
    print(f"  {s:9s}: {son[s].mean():.3f} +/- {son[s].std(ddof=1):.3f}")

# --- Veri ozeti: Methods'taki sayilar buradan gelir ---
sinif = df_tum["class"].value_counts().sort_index()
ozet = pd.DataFrame({
    "anahtar": ["veri.kayit", "veri.kisi", "veri.fs", "veri.ornek",
                "veri.dinlenme", "veri.aktif", "veri.isaretsiz", "veri.disarida"],
    "deger":   [72,
                int(df_tum["kisi"].nunique()),
                1000,
                int(len(df_tum)),
                int(sinif.get(1, 0)),
                int(sinif.loc[2:7].sum()),
                int(sinif.get(0, 0)),
                f"{100*sinif.get(0,0)/len(df_tum):.1f}"],
})
ozet.to_csv("veri_ozeti.csv", index=False)
print("\n", ozet.to_string(index=False))
print("\nveri.kayit = 72 sabit yazildi; dosya sayiniz farkliysa duzeltin.")
