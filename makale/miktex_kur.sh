#!/usr/bin/env bash
# MiKTeX kurulumu (Debian 13 "trixie", amd64) + makalenin ilk derlemesi.
# Kaynak: https://miktex.org/download  -- resmi depo ve resmi adimlar.
# Calistirma:  bash miktex_kur.sh      (sudo parolanizi terminalde siz yazarsiniz)
# Ekrandaki cikti kurulum.log dosyasina da yazilir; parola yazilmaz.
cd "$(dirname "$(readlink -f "$0")")" || exit 1
if [ "$(id -u)" = 0 ]; then echo "Bu betigi sudo ile degil, normal kullanicinizla calistirin."; exit 1; fi
. /etc/os-release
if [ "$VERSION_CODENAME" != trixie ]; then echo "Bu betik Debian 13 icindir; bu sistem: $PRETTY_NAME"; exit 1; fi
if ! sudo -v; then echo "sudo yetkisi alinamadi. Kurulum yapilmadi."; exit 1; fi
exec > >(tee kurulum.log) 2>&1
dur() { echo "HATA: $1"; echo "SONUC: BASARISIZ"; exit 1; }
set -o pipefail

echo "== 1/5 MiKTeX deposu ekleniyor"
sudo apt-get update -qq
sudo apt-get install -y curl gnupg ca-certificates || dur "curl/gnupg kurulamadi"
curl -fsSL https://miktex.org/download/key | sudo gpg --dearmor --yes -o /usr/share/keyrings/miktex.gpg || dur "MiKTeX anahtari alinamadi"
sudo chmod 644 /usr/share/keyrings/miktex.gpg
echo "deb [signed-by=/usr/share/keyrings/miktex.gpg] https://miktex.org/download/debian trixie universe" | sudo tee /etc/apt/sources.list.d/miktex.list >/dev/null
sudo apt-get update || dur "paket listesi alinamadi"

echo "== 2/5 MiKTeX kuruluyor"
sudo apt-get install -y miktex || dur "miktex paketi kurulamadi"

echo "== 3/5 Kullanici kurulumu tamamlaniyor"
export PATH="$HOME/bin:$PATH"
if [ ! -x "$HOME/bin/pdflatex" ]; then miktexsetup finish || dur "miktexsetup tamamlanamadi"; fi
initexmf --set-config-value '[MPM]AutoInstall=1' || dur "otomatik paket kurulumu acilamadi"

echo "== 4/5 LaTeX paketleri (birkac dakika surebilir)"
miktex packages update-package-database || echo "UYARI: paket veritabani guncellenemedi"
miktex packages update || echo "UYARI: guncelleme atlandi"
for p in elsarticle orcidlink cm-super algorithms algorithmicx booktabs pgf; do
  miktex packages install "$p" || echo "not: $p zaten kurulu ya da derlemede kurulacak"
done

echo "== 5/5 Makale derleniyor"
bash ./derle.sh; r=$?
if [ $r = 2 ]; then echo "SONUC: MiKTeX KURULDU, yalniz Figure_2.pdf eksik"; exit 0; fi
[ $r = 0 ] || dur "derleme tamamlanamadi"
echo "SONUC: TAMAM"
