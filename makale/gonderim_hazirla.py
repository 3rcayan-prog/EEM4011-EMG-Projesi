"""Dergiye yuklenecek dosyalari 'gonderim/' klasorunde hazirlar; HICBIR SEY GONDERMEZ.
Calistirma: python3 gonderim_hazirla.py <kaynak klasoru> <cikti klasoru>
Kaynak .tex dosyalarindaki yorum satirlari (ic notlar) kopyadan cikarilir, asillari degismez."""
import re, sys, pathlib, shutil, zipfile
K, C = map(pathlib.Path, sys.argv[1:3]); C.mkdir(parents=True, exist_ok=True)
oku = lambda a: (K / a).read_text(encoding='utf8')
TEX = ['main.tex', 'govde_methods.tex', 'govde_results.tex', 'govde_discussion.tex', 'sonuclar.tex']
temiz = {a: re.sub(r'(?m)^[ \t]*%.*\n', '', oku(a)) for a in TEX}
temiz = {a: re.sub(r'(?m)(?<!\\)[ \t]+%%.*$', '', t) for a, t in temiz.items()}
with zipfile.ZipFile(C / 'Kaynak_dosyalar.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for a, t in temiz.items(): z.writestr(a, t)
    for a in ['refs.bib', 'main.bbl', 'Figure_2.pdf', 'Figure_3.pdf', 'hypcap.sty', 'letltxmacro.sty', 'grfext.sty']:
        z.write(K / a, a)
shutil.copy(K / 'main.pdf', C / 'Makale.pdf'); shutil.copy(K / 'highlights.txt', C / 'highlights.txt')
(C / 'Cover_letter.txt').write_text(oku('KAPAK_MEKTUBU.md'), encoding='utf8')

deger = dict(re.findall(r'\\sonucyaz\{([^}]+)\}\{([^}]*)\}', oku('sonuclar.tex')))
def duz(t):
    t = re.sub(r'\\sonuc\{([^}]+)\}', lambda m: deger[m[1]], t)
    for a, b in [('$F_1$', 'F1'), ('\\pm', '±'), ('$', ''), ('~', ' '), ('--', '-'), ('\\&', '&')]: t = t.replace(a, b)
    return ' '.join(t.split())
m = temiz['main.tex']; al = lambda r: duz(re.search(r, m, re.S)[1])
bilgi = f"""GONDERIM SAYFASINA YAPISTIRILACAK METINLER
(Makaledeki metinlerden otomatik alindi. Gonderim yalniz hocanin yaninda yapilir.)

TITLE
{al(r'\\title\{(.*?)\}\n')}

ABSTRACT
{al(r'begin\{abstract\}(.*?)\\end\{abstract\}')}

KEYWORDS
{al(r'begin\{keyword\}(.*?)\\end\{keyword\}').replace(' \\sep ', '; ').replace(' \\sep', ';')}

HIGHLIGHTS
{oku('highlights.txt').strip()}

FUNDING
{al(r'section\*\{Funding\}(.*?)\\section')}

DATA AND CODE
{re.sub(r' *\\cite\{[^}]*\}', '', al(r'section\*\{Data and code availability\}(.*?)\\section'))}
Dataset links: https://doi.org/10.24432/C5ZP5C  and  https://doi.org/10.5281/zenodo.4421500
"""
(C / 'Forma_yapistirilacak_metinler.txt').write_text(bilgi, encoding='utf8')
artik = [a for a, t in temiz.items() if re.search(r'(?i)hoca|TODO|adim \d|hafta', t)]
print('ic not kalan dosya:', artik or 'yok'); print(bilgi)
