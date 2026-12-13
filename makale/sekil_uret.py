"""sonuclar.csv -> sekiller/Figure_3.pdf
Calistirma: python3 sekil_uret.py   (Windows'ta: python sekil_uret.py). Bir kez: pip install matplotlib
Dergi olcusu: tek sutun genisligi (88 mm), 8 pt yazi, vektor PDF, gomulu yazi tipi, baslik sekil icinde YOK.
EEM4011 EMG PROJESI ICIN UYARLANDI: sutunlar kat, baseline, dummy, onerilen; metrik ornek bazli F1 (yuksek iyi).
Sekil 1 TikZ akis diyagramidir (metinde), Sekil 2 zarf ve esik grafigidir (colab_sekil2.py), bu betik Sekil 3'u uretir.
Sekli bu betik cizer; sekil yapay zekaya urettirilmez. Bu kod sohbete dergi olcusune gore duzelttirildi;
Elsevier kurali geregi Methods'ta aracin adi, surumu ve gelistiricisi beyan edilir (HAFTA 5-A)."""
import csv, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.size': 8, 'font.family': 'serif', 'pdf.fonttype': 42, 'axes.linewidth': 0.6})
kat = list(csv.DictReader(open('sonuclar.csv', encoding='utf-8-sig')))
seri = {'baseline': 'Baseline', 'dummy': 'Reference', 'onerilen': 'Proposed'}
v = {k: [float(r[k]) for r in kat] for k in seri}

fig, ax = plt.subplots(figsize=(88 / 25.4, 62 / 25.4))
x = range(len(seri))
for i in range(len(kat)):                                   # her kat icin eslestirilmis ince gri cizgi
    ax.plot(list(x), [v[k][i] for k in seri], color='0.75', lw=0.6, zorder=1)
for xi, (k, etiket) in enumerate(seri.items()):
    mark = ['o', '^', 's'][xi]
    ax.scatter([xi] * len(kat), v[k], s=16, marker=mark, color=['#2a78d6', '#7a7a7a', '#eb6834'][xi],
               zorder=2, label=etiket)
    m = sum(v[k]) / len(v[k])
    ax.plot([xi - 0.14, xi + 0.14], [m, m], color='0.1', lw=1.6, zorder=3)
ax.set_xlim(-0.5, len(seri) - 0.5)
ax.set_xticks(list(x), [seri[k] for k in seri])
ax.set_ylabel('Sample-wise $F_1$ score (unitless)')
ax.spines[['top', 'right']].set_visible(False)
ax.grid(axis='y', lw=0.3, color='0.88')
ax.set_axisbelow(True)
fig.tight_layout(pad=0.4)
os.makedirs('sekiller', exist_ok=True)
fig.savefig('sekiller/Figure_3.pdf')
print('sekiller/Figure_3.pdf: tamam')
