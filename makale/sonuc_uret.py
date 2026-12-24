r"""sonuclar.csv + veri_ozeti.csv + deney_ozet.csv + epn_ozet.csv  ->  sonuclar.tex
Calistirma: python3 sonuc_uret.py   (Windows'ta: python sonuc_uret.py). Dort CSV bu betikle AYNI klasorde olmalidir.
Makaledeki HER sonuc sayisi bu dosyanin urettigi makrolardan gelir; metne elle sayi yazilmaz.

EEM4011 EMG PROJESI ICIN UYARLANDI.
  sonuclar.csv sutunlari: kat, baseline, dummy, onerilen   (her satir BIR KAT; satir sayisi kat.n)
  Standart sapma, notebook'taki np.std ile ayni olsun diye ANAKUTLE (N bolen) kuralindadir.
deney_ozet.csv: ek deneylerin ozeti; deney.py uretir (adim ayirma, olcutler, yayimlanmis dedektor, kisi bazli test).
veri_ozeti.csv: icinde virgul olan sayilar CIFT TIRNAK icinde yazilir ("4,237,908"), yoksa sutun ayraci sanilir.
Tanimsiz anahtar PDF'te kalin ??anahtar olarak gorunur; her teslimden once PDF'te ?? arayiniz.
"""
import csv, math, statistics as st

def f3(v):
    s = f'{v:.3f}'
    return '0.000' if float(s) == 0 else s.replace('-', '\\ensuremath{-}')

def anakutle_ss(v):
    m = st.mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / len(v))

satir = list(csv.DictReader(open('sonuclar.csv', encoding='utf-8-sig')))
sut = {'base': 'baseline', 'dummy': 'dummy', 'yeni': 'onerilen'}

S = {'kat.n': len(satir)}
for on, ad in sut.items():
    v = [float(r[ad]) for r in satir]
    S[on + '.ort'] = f3(st.mean(v))
    S[on + '.ss'] = f3(anakutle_ss(v))
    S[on + '.min'] = f3(min(v))
    S[on + '.max'] = f3(max(v))

# Kat basina satir makrolari: Tablo 3'teki her hucre buradan gelir
for i, r in enumerate(satir, start=1):
    for on, ad in sut.items():
        S[f'k{i}.{on}'] = f3(float(r[ad]))

S.update({r['anahtar']: r['deger'] for r in csv.DictReader(open('veri_ozeti.csv', encoding='utf-8-sig'))})
S.update({r['anahtar']: r['deger'] for r in csv.DictReader(open('deney_ozet.csv', encoding='utf-8-sig'))})
S.update({r['anahtar']: r['deger'] for r in csv.DictReader(open('epn_ozet.csv', encoding='utf-8-sig'))})
with open('sonuclar.tex', 'w', encoding='utf-8') as f:
    f.write('% OTOMATIK URETILDI (sonuc_uret.py) -- elle degistirmeyiniz; sonuclar.csv degisince yeniden uretiniz.\n')
    f.writelines(f'\\sonucyaz{{{k}}}{{{v}}}\n' for k, v in S.items())
print('sonuclar.tex:', len(S), 'makro')
