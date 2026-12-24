# =============================================================================
# EEM4011 -- Ikinci veri seti (EMG-EPN-612, 10.5281/zenodo.4421500, CC BY 4.0)
#
# Sorular: (1) UCI'den ogrenilen esik HIC degismeden baska 306 kisiye tasinir mi?
#          (2) Kisiye ozel kalibrasyon, baskalarindan alinan esige gore ne kazandirir?
#          (3) Kac kisiden esik almak yeter?   (4) Baslangic kac ms gec bulunur?
#
# Kurulum: A grubu (306 kisi) yalniz esik icin, B grubu (306 kisi) yalniz test icin.
# B'de her kisinin ilk 5 dinlenme kaydi yalniz "kendi kalibrasyonu" esigine ayrilir ve
# HICBIR kuralda puanlanmaz. Isaretlenmemis bolge yoktur: her ornek puanlanir.
# Aktif = veri setinin elle isaretlenmis baslangic-bitis araligi; gerisi dinlenme.
#
# Calistirma: python deney2.py   (once epn_indir() ile ~1,6 GB iner; fotograf ve kisi
# bilgisi ALINMAZ). uci_raw: deney.py'deki veriyi_yukle() ciktisi.
# =============================================================================
import io, json, os, glob, struct, threading, time, urllib.error, urllib.request, zipfile, zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, pandas as pd
from scipy.signal import butter, sosfiltfilt
from scipy.stats import wilcoxon

FS, SAYIM = 200, 1e5          # UCI degerleri = Myo sayimi x 1e-5
AD = {"noGesture": 0, "fist": 1, "waveIn": 2, "waveOut": 3, "open": 4, "pinch": 5}
HP = butter(3, 30, btype="highpass", fs=FS, output="sos")   # 30-300 Hz'in 200 Hz'de kalan kismi
LP = butter(2, 50, btype="lowpass", fs=FS, output="sos")
PENCERE = {"g50": 10, "g100": 20, "g200": 40, "g300": 60}    # geriye bakan pencereler (ornek)
# ad: (sabit katsayi, esik ustu en az kac ardisik ornek)
KURAL = {"ham1": (3, 0), "yum1": (3, 0), "ham8": (3, 0), "yum8": (3, 0), **{g: (3, 0) for g in PENCERE},
         "geri1": (3, 0), "sol8": (3, 5), "tkeo8": (15, 5)}
IZGARA = np.r_[np.arange(-0.5, 6, 0.25), np.arange(6, 21, 1.0)]
KAL = 5                       # kendi kalibrasyonuna ayrilan dinlenme kaydi sayisi


def epn_indir(klasor):
    """Zip'in yalniz JSON dosyalarini HTTP Range ile okur; sinyal + etiket saklar."""
    os.makedirs(klasor, exist_ok=True)
    url = "https://zenodo.org/api/records/4421500/files/EMG-EPN612%20Dataset.zip/content"
    N, KU, kilit, son = 5483385161, 2_000_000, threading.Lock(), [0.0]

    def al(a, b):
        for k in range(8):
            with kilit:
                time.sleep(max(0, son[0] + 1.05 - time.time())); son[0] = time.time()
            try:
                return urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"}), timeout=180).read()
            except urllib.error.HTTPError as e:
                time.sleep(65 if e.code == 429 else 5 * (k + 1))
            except Exception:
                time.sleep(5 * (k + 1))
        raise RuntimeError("indirilemedi")

    kuyruk = al(N - KU, N - 1)

    class Uzak(io.RawIOBase):
        p = 0
        def seekable(s): return True
        def readable(s): return True
        def tell(s): return s.p
        def seek(s, o, w=0):
            s.p = {0: o, 1: s.p + o, 2: N + o}[w]; return s.p
        def readinto(s, b):
            a = s.p - (N - KU); d = kuyruk[a:a + len(b)]; b[:len(d)] = d; s.p += len(d); return len(d)

    def isle(i):
        p = i.filename.split("/"); f = f"{klasor}/{'A' if 'training' in p[1] else 'B'}{int(p[2][4:]):03d}.npz"
        if os.path.exists(f):
            return
        d = al(i.header_offset, i.header_offset + 430 + i.compress_size); n, m = struct.unpack("<HH", d[26:30]); o = 30 + n + m
        j = json.loads(zlib.decompress(d[o:o + i.compress_size], -15)); X, M = [], []
        for b in ("trainingSamples", "testingSamples"):
            for s in j[b].values():
                if s.get("gestureName") is None:      # B grubunun yarisi etiketsiz dagitilir
                    continue
                e = np.array([s["emg"][f"ch{c}"] for c in range(1, 9)], dtype=np.int16).T; g = s.get("groundTruthIndex") or [0, 0]
                t = s.get("groundTruth", [])
                X.append(e); M.append([AD[s["gestureName"]], g[0], g[1], len(e), b == "testingSamples", len(t), sum(t or [0])])
        np.savez_compressed(f + ".tmp.npz", X=np.concatenate(X), M=np.array(M, dtype=np.int64)); os.replace(f + ".tmp.npz", f)

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(isle, [i for i in zipfile.ZipFile(Uzak()).infolist() if i.filename.endswith(".json")]))


# --- Isaretler: her kayit ayri islenir, kayitlar arasina pencere tasmaz -------
def isaretler(X, n):
    """X: (toplam ornek, 8) sayim; n: kayit uzunluklari."""
    bas = np.r_[0, np.cumsum(n)[:-1]]; kayit = np.repeat(np.arange(len(n)), n)
    b, s = bas[kayit], (bas + n)[kayit]; i = np.arange(len(X))
    kum = np.r_[np.zeros((1, 8)), np.cumsum(X.astype(float) ** 2, axis=0)]

    def rms(on, art):        # [i-on, i+art) araliginda, kayit sinirinda kirpilmis RMS
        a, c = np.maximum(i - on, b), np.minimum(i + art, s)
        return np.sqrt(np.maximum(kum[c] - kum[a], 0) / (c - a)[:, None])

    # pandas rolling(40, center=True) ile ayni hizalama: [i-20, i+20)
    Z, a = rms(20, 20), np.abs(X)
    S = {"ham1": a[:, 0].astype(float), "yum1": Z[:, 0], "ham8": a.mean(1), "yum8": Z.mean(1)}
    for ad, w in PENCERE.items():
        G = rms(w - 1, 1); S[ad] = G.mean(1)
        if w == 40:
            S["geri1"] = G[:, 0]
    s0, s1 = np.empty(len(X)), np.empty(len(X))
    for L in np.unique(n):   # ayni uzunluktaki kayitlar birlikte suzulur
        k = np.flatnonzero(n == L); I = bas[k][:, None] + np.arange(L)
        x = sosfiltfilt(HP, X[I].astype(float), axis=1)
        y = np.zeros_like(x); y[:, 1:-1] = x[:, 1:-1] ** 2 - x[:, 2:] * x[:, :-2]
        s0[I] = sosfiltfilt(LP, np.abs(x), axis=1).mean(2); s1[I] = sosfiltfilt(LP, np.abs(y), axis=1).mean(2)
    S["sol8"], S["tkeo8"] = s0, s1
    return S, kayit, bas


def oku(f):
    z = np.load(f); X, M = z["X"], z["M"]; n = M[:, 3]
    S, kayit, bas = isaretler(X, n)
    j = np.arange(len(X)) - bas[kayit]
    aktif = (M[kayit, 0] > 0) & (j >= M[kayit, 1] - 1) & (j < M[kayit, 2])     # indisler 1'den baslar
    kal = np.zeros(len(n), bool); kal[np.flatnonzero(M[:, 0] == 0)[:KAL]] = True
    return S, M, kayit, bas, aktif, kal


def uzun(p, kayit, n):
    if n == 0:
        return p
    e = np.flatnonzero(np.r_[True, (p[1:] != p[:-1]) | (kayit[1:] != kayit[:-1]), True]); boy = np.diff(e)
    return np.repeat(p[e[:-1]] & (boy > n), boy)


def olcut(t, g):
    TP, FP, FN, TN = [float(np.sum(v)) for v in (t & g, t & ~g, ~t & g, ~t & ~g)]
    se, sp = TP / (TP + FN), TN / (TN + FP); den = np.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
    return dict(F1=2 * TP / (2 * TP + FP + FN), duyarlilik=se, ozgulluk=sp, BA=(se + sp) / 2, MCC=(TP * TN - FP * FN) / den if den else 0.0)


def istatistik_al(v):
    return np.array([len(v), v.sum(), (v ** 2).sum()])


def esik(T, k):              # T: (n, toplam, kareler toplami); pandas gibi ddof=1
    n, s, q = T; m = s / n
    return m + k * np.sqrt((q - n * m * m) / (n - 1))


# --- 1. gecis: A grubunun dinlenme istatistikleri ----------------------------
def gecis1(f):
    S, M, kayit, bas, aktif, kal = oku(f); d = M[kayit, 0] == 0
    return os.path.basename(f)[:-4], {k: istatistik_al(v[d]) for k, v in S.items()}


# --- 2. gecis: A'da katsayi secimi icin dengeli dogruluk egrisi --------------
def gecis2(a):
    f, T = a; S, M, kayit, bas, aktif, kal = oku(f); R = {}
    puan, kd = ~kal[kayit], kal[kayit]; a1, a0 = aktif & puan, ~aktif & puan
    for ad, (h0, n) in KURAL.items():
        R[ad] = np.array([[(p := uzun(S[ad] > esik(T[ad], h), kayit, n))[aktif].mean(), (~p[~aktif]).mean()] for h in IZGARA]).mean(1)
        # ayni secim, esik kisinin KENDI ilk 5 dinlenme kaydindan kurulunca (kalibrasyon da en iyi katsayisini alsin)
        K = istatistik_al(S[ad][kd])
        R["kendi_" + ad] = np.array([[(p := uzun(S[ad] > esik(K, h), kayit, n))[a1].mean(), (~p[a0]).mean()] for h in IZGARA]).mean(1)
    return R


# --- 3. gecis: B grubunda test ------------------------------------------------
def gecis3(a):
    f, ESIK, ADAY, H = a; u = os.path.basename(f)[:-4]; S, M, kayit, bas, aktif, kal = oku(f)
    puan = ~kal[kayit]; kd = kal[kayit]; P, G, N = [], [], []
    kendi = {ad: esik(istatistik_al(S[ad][kd]), KURAL[ad][0]) for ad in KURAL}
    kendi_s = {ad: esik(istatistik_al(S[ad][kd]), H["kendi_" + ad]) for ad in KURAL}
    P.append(dict(kisi=u, kural="hep_aktif", kaynak="-", **olcut(np.ones(puan.sum(), bool), aktif[puan])))
    for kay, E in {**ESIK, "kendi": kendi, "kendi_secimli": kendi_s}.items():
        for ad, t in E.items():
            p = uzun(S[ad] > t, kayit, KURAL[ad][1])
            P.append(dict(kisi=u, kural=ad, kaynak=kay, esik=t, **olcut(p[puan], aktif[puan])))
            if ad not in list(PENCERE) + ["yum8"]:
                continue
            # Baslangic: hareket kayitlari; dinlenmede yanlis alarm: kalibrasyona ayrilmayan dinlenme kayitlari
            for r in range(len(M)):
                q = p[bas[r]:bas[r] + M[r, 3]]
                if M[r, 0] == 0:
                    if not kal[r]:
                        G.append((u, ad, kay, 0, np.nan, "alarm" if q.any() else "sessiz", int(np.sum(q[1:] & ~q[:-1]) + q[0]), M[r, 3]))
                    continue
                g0, g1 = M[r, 1] - 1, M[r, 2]; a0 = max(g0 - 20, 0)      # 100 ms erken pay
                if q[a0]:
                    G.append((u, ad, kay, 1, np.nan, "zaten_acik", 0, M[r, 3])); continue
                w = np.flatnonzero(q[a0:g1])
                G.append((u, ad, kay, 1, (a0 + w[0] - g0) / FS * 1000, "bulundu", 0, M[r, 3]) if len(w) else (u, ad, kay, 1, np.nan, "kacti", 0, M[r, 3]))
    s = S["g200"]; akt, din = np.sort(s[puan & aktif]), np.sort(s[puan & ~aktif])
    for t in ADAY:           # kac kisi yeter: aday esiklerde dengeli dogruluk
        N.append(((len(akt) - np.searchsorted(akt, t, "right")) / len(akt) + np.searchsorted(din, t, "right") / len(din)) / 2)
    return P, G, N


def uci_esikleri(raw):
    """UCI'nin 36 kisisinin class 1 ornekleri; 200 ms pencere, sayim birimine cevrilir."""
    K = [f"channel{c}" for c in range(1, 9)]; V = {k: [] for k in ("ham1", "yum1", "ham8", "yum8", "g200", "geri1")}
    for _, g in raw.groupby("dosya", sort=True):
        X = g[K]; d = (g["class"] == 1).to_numpy()
        Z = np.sqrt((X ** 2).rolling(200, center=True, min_periods=1).mean()); Q = np.sqrt((X ** 2).rolling(200, min_periods=1).mean())
        for k, v in {"ham1": X["channel1"].abs(), "yum1": Z["channel1"], "ham8": X.abs().mean(axis=1), "yum8": Z.mean(axis=1),
                     "g200": Q.mean(axis=1), "geri1": Q["channel1"]}.items():
            V[k].append(v.to_numpy()[d])
    return {k: float(esik(istatistik_al(np.concatenate(v) * SAYIM), 3)) for k, v in V.items()}


def uci_etiket_kaymasi(raw):
    """Zarf (40 ms), etiketin basladigi andan ne kadar once yari seviyeye cikiyor? (ms)"""
    K = [f"channel{c}" for c in range(1, 9)]; out = []
    for _, g in raw.groupby("dosya", sort=True):
        c = g["class"].fillna(0).to_numpy(); t = g["time"].to_numpy(float)
        E = np.sqrt((g[K] ** 2).rolling(40, center=True, min_periods=1).mean()).mean(axis=1).rolling(40, center=True, min_periods=1).mean().to_numpy()
        din = np.median(E[c == 1]); e = np.flatnonzero(np.r_[True, c[1:] != c[:-1], True])
        for a, b in zip(e[:-1], e[1:]):
            if 2 <= c[a] <= 7:
                yari = din + 0.5 * (np.median(E[a:b]) - din); alt = np.flatnonzero(E[max(a - 2500, 0):a] <= yari)
                if len(alt):
                    out.append(t[a] - t[max(a - 2500, 0) + alt[-1]])
    return np.array(out)


def boot(d, seed=0):
    d = np.asarray(d, float); r = np.random.default_rng(seed)
    b = d[r.integers(0, len(d), (10000, len(d)))].mean(1); return np.percentile(b, [2.5, 97.5])


def calistir(klasor, uci_raw, isci=4):
    A, B = sorted(glob.glob(klasor + "/A*.npz")), sorted(glob.glob(klasor + "/B*.npz"))
    print("A", len(A), "B", len(B), flush=True)
    with ProcessPoolExecutor(isci) as ex:
        g1 = dict(ex.map(gecis1, A, chunksize=4)); T = {k: sum(v[k] for v in g1.values()) for k in KURAL}
        print("1. gecis tamam", flush=True)
        C = list(ex.map(gecis2, [(f, T) for f in A], chunksize=4))
        H = {k: float(IZGARA[int(np.argmax(np.mean([c[k] for c in C], axis=0)))]) for k in list(KURAL) + ["kendi_" + k for k in KURAL]}
        print("2. gecis tamam", H, flush=True)
        ESIK = {"diger": {k: float(esik(T[k], KURAL[k][0])) for k in KURAL},
                "diger_secimli": {k: float(esik(T[k], H[k])) for k in KURAL}, "uci": uci_esikleri(uci_raw)}
        # kac kisi yeter: A'dan N kisi cek, esigi yalniz onlardan kur (200 tekrar)
        r, kisiler, ADAY, KIM = np.random.default_rng(0), list(g1), [], []
        for N in (1, 2, 5, 10, 20, 50, 100, 306):
            for _ in range(1 if N == 306 else 200):
                s = r.choice(kisiler, N, replace=False); ADAY.append(float(esik(sum(g1[u]["g200"] for u in s), 3))); KIM.append(N)
        O = list(ex.map(gecis3, [(f, ESIK, ADAY, H) for f in B], chunksize=4))
    P = pd.DataFrame([x for o in O for x in o[0]])
    G = pd.DataFrame([x for o in O for x in o[1]], columns=["kisi", "kural", "kaynak", "hareket", "gecikme", "durum", "alarm", "n"])
    N = pd.DataFrame({"N": KIM, "esik": ADAY, "BA": np.mean([o[2] for o in O], axis=0)})
    return P, G, N, ESIK, H


def gecikme_ozeti(G):
    out = []
    for (ad, kay), g in G.groupby(["kural", "kaynak"]):
        h, d = g[g.hareket == 1], g[g.hareket == 0]; b = h[h.durum == "bulundu"]
        out.append(dict(kural=ad, kaynak=kay, n=len(h), medyan=b.gecikme.median(), q1=b.gecikme.quantile(.25), q3=b.gecikme.quantile(.75),
                        p90=b.gecikme.quantile(.9), bulundu=100 * len(b) / len(h), kacti=100 * (h.durum == "kacti").mean(),
                        zaten_acik=100 * (h.durum == "zaten_acik").mean(), ilk125=100 * (b.gecikme <= 125).sum() / len(h),
                        alarm_dk=d.alarm.sum() / (d.n.sum() / FS / 60), alarmli_kayit=100 * (d.durum == "alarm").mean()))
    return pd.DataFrame(out)


def eslestir(P, a, b, metrik="BA"):
    f = lambda x: P[(P.kural == x[0]) & (P.kaynak == x[1])].set_index("kisi")[metrik]
    d = (f(a) - f(b)).dropna(); alt, ust = boot(d)
    return dict(a="/".join(a), b="/".join(b), metrik=metrik, n=len(d), fark=d.mean(), alt=alt, ust=ust, iyi=int((d > 0).sum()),
                kotu=int((d < 0).sum()), p=wilcoxon(d).pvalue)


# Makalede kullanilan karsilastirmalar (B grubu, n = 306 kisi); Holm duzeltmesi bu listenin tamamina uygulanir
CIFT = [(("yum8", "uci"), ("yum8", "diger_secimli")), (("yum8", "uci"), ("yum8", "kendi_secimli")), (("g200", "uci"), ("g200", "kendi_secimli")),
        (("yum8", "diger_secimli"), ("yum1", "diger_secimli")), (("yum8", "diger_secimli"), ("ham8", "diger_secimli")),
        (("yum8", "diger_secimli"), ("sol8", "diger_secimli")), (("yum8", "diger_secimli"), ("tkeo8", "diger_secimli")),
        (("g200", "uci"), ("yum8", "uci"))]


def ozetle(P, G, N, E, H, kayma):
    f = lambda v: f"{v:.3f}"; O = {}
    for (kay, ad), g in P.groupby(["kaynak", "kural"], sort=False):
        on = f"e.{kay if kay != '-' else 'yok'}.{ad}"
        for m in ["F1", "duyarlilik", "ozgulluk", "BA", "MCC"]:
            O[f"{on}.{m}.ort"], O[f"{on}.{m}.ss"], O[f"{on}.{m}.med"] = f(g[m].mean()), f(g[m].std(ddof=1)), f(g[m].median())
        O[f"{on}.az80"] = int((g.BA < 0.8).sum())
    for k, v in H.items():
        O[f"e.h.{k}"] = f"{v:g}"
    for k, v in E.items():
        for a in ("yum8", "g200"):
            O[f"e.esik.{k}.{a}"] = f"{v[a]:.2f}"
    for n, g in N.groupby("N"):
        O[f"e.N{n}.med"], O[f"e.N{n}.alt"], O[f"e.N{n}.ust"] = [f(x) for x in np.percentile(g.BA, [50, 5, 95])]
    L = gecikme_ozeti(G)
    for r in L.itertuples():
        on = f"e.gec.{r.kaynak}.{r.kural}"
        O.update({f"{on}.{m}": f"{getattr(r, m):.0f}" for m in ("medyan", "q1", "q3", "p90")})
        O.update({f"{on}.{m}": f"{getattr(r, m):.1f}" for m in ("bulundu", "kacti", "zaten_acik", "alarm_dk", "alarmli_kayit")})
    T = pd.DataFrame([eslestir(P, a, b) for a, b in CIFT]); s = T.p.argsort(); q = np.empty(len(T))
    q[s] = np.minimum(1, np.maximum.accumulate(T.p.to_numpy()[s] * (len(T) - np.arange(len(T))))); T["p_holm"] = q
    for i, r in enumerate(T.itertuples(), 1):
        O.update({f"e.t{i}.fark": f(r.fark), f"e.t{i}.alt": f(r.alt), f"e.t{i}.ust": f(r.ust), f"e.t{i}.iyi": r.iyi,
                  f"e.t{i}.p": "<0.001" if r.p_holm < 0.001 else f"={r.p_holm:.3f}"})
    O["e.t1.mutlak"], O["e.t8.mutlak"] = f(abs(T.fark.iloc[0])), f(abs(T.fark.iloc[7]))
    O.update({"e.n": P.kisi.nunique(), "e.hareket": f"{int(L.n.iloc[0]):,}", "e.kayma.med": f"{np.median(kayma):.0f}",
              "e.kayma.q1": f"{np.percentile(kayma, 25):.0f}", "e.kayma.q3": f"{np.percentile(kayma, 75):.0f}", "e.kayma.n": len(kayma)})
    return pd.DataFrame({"anahtar": list(O), "deger": list(O.values())}), T, L



def ek_ozet(P, klasor):
    """Ortak esigin zayif kaldigi kisilerde kendi kalibrasyonu ne yapiyor; hareketler arasi dinlenme ayri dinlenmeden yuksek mi?"""
    w = P.pivot_table(index="kisi", columns=["kural", "kaynak"], values="BA"); a, b = w[("yum8", "uci")], w[("yum8", "kendi_secimli")]; z = a < 0.8

    def oran(f):
        S, M, kayit, bas, aktif, kal = oku(f); j = np.arange(len(kayit)) - bas[kayit]; e = S["yum8"]
        uzak = (M[kayit, 0] > 0) & ((j < M[kayit, 1] - 41) | (j > M[kayit, 2] + 100))     # isaretli araliktan uzak
        return np.median(e[uzak]) / np.median(e[M[kayit, 0] == 0])
    r = np.array([oran(f) for f in sorted(glob.glob(klasor + "/B*.npz"))]); q = np.percentile(r, [25, 50, 75])
    return pd.DataFrame([("e.zayif.n", int(z.sum())), ("e.zayif.iyi", int((b[z] > a[z]).sum())), ("e.din.q1", f"{q[0]:.2f}"), ("e.din.med", f"{q[1]:.2f}"),
                         ("e.din.q3", f"{q[2]:.2f}"), ("e.din.n", int((r > 1).sum()))], columns=["anahtar", "deger"])


if __name__ == "__main__":
    from deney import veriyi_yukle
    epn_indir("epn"); raw = veriyi_yukle()
    P, G, N, E, H = calistir("epn", raw); OZ, T, L = ozetle(P, G, N, E, H, uci_etiket_kaymasi(raw))
    P.round(4).to_csv("epn_kisi.csv", index=False); N.round(4).to_csv("epn_kac_kisi.csv", index=False)
    L.round(3).to_csv("epn_gecikme.csv", index=False); T.to_csv("epn_istatistik.csv", index=False); pd.concat([OZ, ek_ozet(P, "epn")]).to_csv("epn_ozet.csv", index=False)
