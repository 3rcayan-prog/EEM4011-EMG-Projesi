# =============================================================================
# EEM4011 -- Ek deneyler: adim ayirma, ek olcutler, yayimlanmis dedektor
# Colab'da: bu dosyayi yukleyip  !python deney.py  ya da tek hucre olarak calistirin.
# Veri yoksa UCI'den kendisi indirir. Sure: birkac dakika.
#
# Uretir:
#   deney_kat.csv          kural x kat   (F1, duyarlilik, ozgulluk, BA, MCC, sayilar)
#   deney_kisi.csv         kural x kisi  (ayni olcutler + AUC), n = 36
#   deney_istatistik.csv   onerilen kural ile digerleri: kisi bazinda eslestirilmis fark
#   deney_ozet.csv         makaledeki makrolar (anahtar,deger)
#
# Degismeyenler: ayni 5 kat (GroupKFold), esik YALNIZ egitim kisilerinin class 1
# orneklerinden, class 0 ve etiketi bos satir puanlanmaz.
# =============================================================================
import glob, io, os, urllib.request, zipfile
import numpy as np, pandas as pd
from scipy.signal import butter, sosfiltfilt
from scipy.stats import wilcoxon
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold

W, K_SABIT, FS = 200, 3, 1000
KANAL = [f"channel{c}" for c in range(1, 9)]
URL = "https://archive.ics.uci.edu/static/public/481/emg+data+for+gestures.zip"


def veriyi_yukle(klasor="uci"):
    if not glob.glob(f"{klasor}/**/*raw_data*.txt", recursive=True):
        zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL).read())).extractall(klasor)
    P = []
    for i, f in enumerate(sorted(glob.glob(f"{klasor}/**/*raw_data*.txt", recursive=True))):
        d = pd.read_csv(f, sep="\t")
        d["kisi"] = os.path.basename(os.path.dirname(f))
        d["dosya"] = i
        P.append(d)
    return pd.concat(P, ignore_index=True)


# --- Isaretler ---------------------------------------------------------------
def rms(X, ortali=True):
    return np.sqrt((X ** 2).rolling(W, center=ortali, min_periods=1).mean())


# Solnik ve ark. 2010 (10.1007/s00421-010-1521-8): 30-300 Hz bant geciren (6. derece)
# -> [TKEO] -> dogrultma -> 50 Hz alcak geciren (2. derece, sifir faz)
BP = butter(3, [30, 300], btype="bandpass", fs=FS, output="sos")
LP = butter(2, 50, btype="lowpass", fs=FS, output="sos")


def solnik(X, tkeo):
    x = sosfiltfilt(BP, X, axis=0)
    if tkeo:
        y = np.zeros_like(x)
        y[1:-1] = x[1:-1] ** 2 - x[2:] * x[:-2]
        x = y
    return sosfiltfilt(LP, np.abs(x), axis=0)


def isaretler(raw):
    P = []
    for _, g in raw.groupby("dosya", sort=True):
        X = g[KANAL]
        Z, a = rms(X), X.abs()
        s0, s1 = solnik(X.to_numpy(), False), solnik(X.to_numpy(), True)
        d = {"ham1": a["channel1"], "yum1": Z["channel1"], "ham8": a.mean(axis=1),
             "yum8": Z.mean(axis=1), "geri8": rms(X, ortali=False).mean(axis=1),
             "sol1": s0[:, 0], "tkeo1": s1[:, 0], "sol8": s0.mean(1), "tkeo8": s1.mean(1)}
        d.update({f"y{c}": Z[f"channel{c}"] for c in range(1, 9)})
        P.append(pd.DataFrame(d, index=g.index))
    return pd.concat(P).sort_index()


# ad: (h, esik ustu en az kac ardisik ornek). Yayimlanan degerler: h=3 / TKEO ile h=15, 25 ornek.
KURAL = {"ham1": (K_SABIT, 0), "yum1": (K_SABIT, 0), "ham8": (K_SABIT, 0), "yum8": (K_SABIT, 0),
         "geri8": (K_SABIT, 0), "sol1": (3, 25), "tkeo1": (15, 25), "sol8": (3, 25), "tkeo8": (15, 25),
         **{f"y{c}": (K_SABIT, 0) for c in range(1, 9)}}
# Ikinci ayar: h yalniz EGITIM kisilerinde dengeli dogruluga gore bu izgaradan secilir.
IZGARA = np.r_[np.arange(-0.5, 6, 0.25), np.arange(6, 21, 1.0)]
SECIMLI = ["ham1", "yum1", "ham8", "yum8", "sol1", "tkeo1", "sol8", "tkeo8"]


def ardisik(p, dosya, n):
    """n'den UZUN esik ustu kosular aktif sayilir (Solnik ve ark.)."""
    if n == 0:
        return p
    e = np.flatnonzero(np.r_[True, (p[1:] != p[:-1]) | (dosya[1:] != dosya[:-1]), True])
    boy = np.diff(e)
    return np.repeat(p[e[:-1]] & (boy > n), boy)


def olcut(t, g):
    TP, FP = float(np.sum(t & g)), float(np.sum(t & ~g))
    FN, TN = float(np.sum(~t & g)), float(np.sum(~t & ~g))
    se, sp = TP / (TP + FN), TN / (TN + FP)
    den = np.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
    return dict(F1=2 * TP / (2 * TP + FP + FN), duyarlilik=se, ozgulluk=sp, BA=(se + sp) / 2,
                MCC=(TP * TN - FP * FN) / den if den > 0 else 0.0, TP=TP, FP=FP, FN=FN, TN=TN)


def calistir(raw):
    S = isaretler(raw)
    cls, kisi, dosya = raw["class"].to_numpy(), raw["kisi"].to_numpy(), raw["dosya"].to_numpy()
    aktif, puan = raw["class"].between(2, 7).to_numpy(), np.isin(cls, range(1, 8))
    kat = list(GroupKFold(n_splits=5).split(raw, groups=kisi))
    KAT, KISI = [], []

    def puanla(ayar, ad, k, te, p, h, s):
        mm = puan[te]
        KAT.append(dict(ayar=ayar, kural=ad, kat=k, h=h, **olcut(p[mm], aktif[te][mm])))
        for u in np.unique(kisi[te]):
            q = mm & (kisi[te] == u)
            auc = np.nan if s is None else roc_auc_score(aktif[te][q], s[te][q])
            KISI.append(dict(ayar=ayar, kural=ad, kat=k, kisi=u, **olcut(p[q], aktif[te][q]), AUC=auc))

    for k, (tr, te) in enumerate(kat, 1):
        puanla("sabit", "hep_aktif", k, te, np.ones(len(te), bool), np.nan, None)
        for ad, (h0, n) in KURAL.items():
            s = S[ad].to_numpy()
            d = s[tr][cls[tr] == 1]
            mu, sd = d.mean(), d.std(ddof=1)
            puanla("sabit", ad, k, te, ardisik(s[te] > mu + h0 * sd, dosya[te], n), h0, s)
            if ad in SECIMLI:
                m, g = puan[tr], aktif[tr][puan[tr]]
                ba = []
                for h in IZGARA:
                    p = ardisik(s[tr] > mu + h * sd, dosya[tr], n)[m]
                    ba.append((p[g].mean() + (~p[~g]).mean()) / 2)
                h = IZGARA[int(np.argmax(ba))]
                puanla("secimli", ad, k, te, ardisik(s[te] > mu + h * sd, dosya[te], n), h, s)
    return pd.DataFrame(KAT), pd.DataFrame(KISI)


def istatistik(KISI, metrik="BA", ref="yum8", seed=0):
    """Kisi bazinda eslestirilmis fark: ortalama, %95 bootstrap araligi, Wilcoxon, Holm."""
    out = []
    for ayar in ["sabit", "secimli"]:
        w = KISI[KISI.ayar == ayar].pivot(index="kisi", columns="kural", values=metrik)
        rng, B = np.random.default_rng(seed), []
        for b in [x for x in SECIMLI if x != ref]:
            d = (w[ref] - w[b]).to_numpy()
            bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
            B.append(dict(ayar=ayar, metrik=metrik, ref=ref, diger=b, fark=d.mean(),
                          alt=np.percentile(bs, 2.5), ust=np.percentile(bs, 97.5),
                          iyi=int((d > 0).sum()), kotu=int((d < 0).sum()), p=wilcoxon(d).pvalue))
        B = pd.DataFrame(B).sort_values("p", ignore_index=True)
        B["p_holm"] = np.minimum(1, np.maximum.accumulate(B.p * (len(B) - B.index)))
        out.append(B)
    return pd.concat(out, ignore_index=True)


def ozetle(raw, KAT, KISI, IST):
    """Makaledeki makrolar. Kat SS'si anakutle (N bolen), notebook ile ayni."""
    f = lambda v: f"{v:.3f}"
    O = {}
    for (ayar, ad), g in KAT.groupby(["ayar", "kural"], sort=False):
        on = f"{'d' if ayar == 'sabit' else 's'}.{ad}"
        for m in ["F1", "duyarlilik", "ozgulluk", "BA", "MCC"]:
            O[f"{on}.{m}.ort"], O[f"{on}.{m}.ss"] = f(g[m].mean()), f(g[m].std(ddof=0))
        if ayar == "secimli":
            O[f"{on}.h.min"], O[f"{on}.h.max"] = f"{g.h.min():g}", f"{g.h.max():g}"
    for (ayar, ad), g in KISI.groupby(["ayar", "kural"], sort=False):
        on = f"{'p' if ayar == 'sabit' else 'q'}.{ad}"
        for m in ["F1", "ozgulluk", "BA", "MCC", "AUC"]:
            O[f"{on}.{m}.ort"], O[f"{on}.{m}.med"], O[f"{on}.{m}.min"] = f(g[m].mean()), f(g[m].median()), f(g[m].min())
    for r in IST.itertuples():
        on = f"{'t' if r.ayar == 'sabit' else 'u'}.{r.diger}"
        O.update({f"{on}.fark": f(r.fark), f"{on}.alt": f(r.alt), f"{on}.ust": f(r.ust), f"{on}.iyi": r.iyi,
                  f"{on}.p": "<0.001" if r.p_holm < 0.001 else f"={r.p_holm:.3f}"})
    g = KISI[(KISI.ayar == "sabit") & (KISI.kural == "yum8")]
    kotu = g.sort_values("BA").iloc[0]
    O.update({"kotu.kisi": kotu.kisi, "kotu.ozgulluk": f(kotu.ozgulluk), "kotu.BA": f(kotu.BA),
              "kotu.F1": f(kotu.F1), "az.ozgulluk": int((g.ozgulluk < 0.95).sum()),
              "az.duyarlilik": int((g.duyarlilik < 0.95).sum())})
    # Ornekleme: 8 kanalin tumu bir onceki satirla ayni mi?
    X, dz = raw[KANAL].to_numpy(), raw["dosya"].to_numpy()
    yeni = np.r_[True, (X[1:] != X[:-1]).any(1) | (dz[1:] != dz[:-1])]
    q = raw.assign(yeni=yeni).groupby("dosya").agg(a=("time", "min"), b=("time", "max"), n=("yeni", "sum"))
    O["tekrar.yuzde"] = f"{100 * (1 - yeni.mean()):.1f}"
    O["tekrar.hz"] = f"{(q.n / (q.b - q.a) * 1000).mean():.0f}"
    O["bos.etiket"] = int(raw["class"].isna().sum())
    return pd.DataFrame({"anahtar": list(O), "deger": list(O.values())})


if __name__ == "__main__":
    raw = globals().get("raw")
    if raw is None:
        raw = veriyi_yukle()
    KAT, KISI = calistir(raw)
    IST = istatistik(KISI)
    OZET = ozetle(raw, KAT, KISI, IST)
    KAT.to_csv("deney_kat.csv", index=False)
    KISI.to_csv("deney_kisi.csv", index=False)
    IST.to_csv("deney_istatistik.csv", index=False)
    OZET.to_csv("deney_ozet.csv", index=False)
    print(KAT.groupby(["ayar", "kural"], sort=False)[["F1", "duyarlilik", "ozgulluk", "BA", "MCC"]].mean().round(3).to_string())
    print(IST.to_string(float_format=lambda v: f"{v:.4g}"))
    print(OZET[~OZET.anahtar.str.match(r"^[dspqtu]\.")].to_string(index=False))
