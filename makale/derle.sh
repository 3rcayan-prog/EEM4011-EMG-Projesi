#!/usr/bin/env bash
# Makaleyi derler: main.tex -> main.pdf.   Calistirma:  bash derle.sh
cd "$(dirname "$(readlink -f "$0")")" || exit 1
export PATH="$HOME/bin:$PATH"
command -v pdflatex >/dev/null || { echo "pdflatex yok: once  bash miktex_kur.sh"; exit 1; }

# MiKTeX'in dil listesi kurulumda bos kalabiliyor; o zaman satir sonunda tireleme yapilmaz
# ve satirlar kenardan tasar. Bossa bir kez olusturulur ve LaTeX bicimi yenilenir.
DIL="$HOME/.miktex/texmfs/config/tex/generic/config/language.dat"
if command -v initexmf >/dev/null && ! grep -q '^english' "$DIL" 2>/dev/null; then
  echo "Tireleme kurallari kuruluyor (bir kez, yarim dakika)..."
  initexmf --mklangs && initexmf --dump=pdflatex >/dev/null 2>&1
  grep -q '^english' "$DIL" 2>/dev/null && echo "Tireleme hazir." || echo "UYARI: tireleme kurulamadi"
fi

# Sekil 2'nin Colab'da uretilen asil dosyasi (Overleaf'tekiyle ayni) bu bilgisayarda aranir.
OZET=e4378734f4f20a14
if [ ! -f Figure_2.pdf ]; then
  while IFS= read -r -d '' f; do
    if [ "$(sha256sum "$f" | cut -c1-16)" = "$OZET" ]; then cp "$f" Figure_2.pdf; echo "Figure_2.pdf bulundu: $f"; break; fi
  done < <(find "$HOME" -xdev -type f -name '*igure_2*.pdf' -size 44330c -print0 2>/dev/null)
fi
if [ ! -f Figure_2.pdf ]; then
  echo "EKSIK: Figure_2.pdf bulunamadi. Overleaf'ten bir kez indirip bu klasore koyun: $PWD"; exit 2
fi

for adim in 1 2 3 4; do
  if [ $adim = 2 ]; then bibtex main | tail -3; continue; fi
  pdflatex -interaction=nonstopmode -file-line-error main.tex >derleme_ciktisi.txt 2>&1
done
hata=$(grep -acE '^(!|[^ ]+\.tex:[0-9]+:)' main.log)
eksik=$(grep -acE 'undefined (references|citations)|(Reference|Citation) .* undefined' main.log)
grep -a "Output written" main.log
tasan=$(grep -aoE 'Overfull .hbox \([0-9]+' main.log | grep -oE '[0-9]+$' | awk '$1>=5' | wc -l)
echo "Hata: $hata | Tanimsiz atif/baglanti: $eksik | Kenardan tasan satir: $tasan"
[ "$hata" = 0 ] && [ "$eksik" = 0 ] && [ "$tasan" = 0 ] && [ -s main.pdf ] && echo "main.pdf hazir."
