# K1 — Tutarlılık denetimi (1. çalıştırma)

Karşılaştırılanlar: `EEM4011_EMG_Projesi.ipynb` çıktıları, `sonuclar.csv`,
`veri_ozeti.csv`, `IDDIA_TABLOSU.md` ve Hafta 5 sonundaki makale
(`main.tex` + `govde_*.tex`).

## Bulunan tutarsızlıklar

**1. Örnekleme hızı — makale "bildirilmemiş" diyor, veri setinin kendi makalesi bildiriyor.**
Methods ve Limitations'ta "bilekliğin asıl örnekleme hızı veri seti
açıklamasında bildirilmemiştir" yazıyor. Ancak veri setinin kaynak makalesi
(Lobov ve ark., *Sensors* 18(4):1122, 2018, DOI 10.3390/s18041122) MYO
bilekliğinin 1 kHz'de örneklendiğini açıkça yazıyor.
**Durum:** düzeltilmedi — onaylı bölüm (Adım 1/3) olduğu için Adım 4 çıktı
sözleşmesi değiştirmeyi yasaklıyor. Hoca onay verirse tek cümlelik düzeltme.

**2. Katılımcı sayısı — 36'ya karşı 37.**
Makale 36 kişi / 72 kayıt diyor; bu bizim indirdiğimiz UCI kümesinin gerçeği.
Kaynak makale ise 37 gönüllüyle çalıştığını bildiriyor. Sayılarımız yanlış
değil, ama farkın nereden geldiği makalede yazmıyor.
**Durum:** düzeltilmedi; Methods'a tek cümle eklenmesi gerekiyor.

**3. Pencere uzunluğu W = 200'ün gerekçesi yazılı değil.**
Methods W'yi veriyor ama neden 200 olduğunu söylemiyor. Veri setinin kendi
makalesi kanal başına RMS'i 200 ms'lik pencerelerde hesaplıyor; 1 kHz'de
200 örnek tam 200 ms, yani seçim kaynakla örtüşüyor.
**Durum:** düzeltilmedi; gerekçe cümlesi eklenebilir (onaylı bölüm).

**4. Sınıf sayımlarında 1 örneklik aritmetik farkı.**
250.055 + 1.262.695 + 2.725.157 = **4.237.907**, Colab çıktısındaki genel
toplam ise 4.237.908.
**Durum:** makaleye yansımıyor — genel toplam hiçbir yerde basılmıyor, yalnız
üç alt toplam ve %64,3 oranı var; oran her iki toplamla da 64,3 çıkıyor.
Kapatmak için Colab'de `df_tum["class"].value_counts(dropna=False)`.

**5. İddia tablosundaki tablo numaraları makaleyle uyuşmuyordu.**
İddia tablosu kat sonuçlarını "Tablo 1" diye gösteriyordu; Adım 4'te literatür
karşılaştırma tablosu Tablo 1 olunca numaralar kaydı.
**Durum:** DÜZELTİLDİ. Makaledeki gerçek sıra: Tablo 1 literatür, Tablo 2
Notation, Tablo 3 Settings, Tablo 4 kat bazlı F1, Tablo 5 karar sayıları.

**6. İddia tablosunda doldurulmamış DOI.**
Üçüncü BSPC makalesinin DOI'si `[KONTROL]` olarak duruyordu.
**Durum:** DÜZELTİLDİ — `10.1016/j.bspc.2025.108506` (Crossref'ten doğrulandı).

**7. Beyanlar bölümü yoktu.**
Yapay zekâ kullanımı, veri/kod erişilebilirliği ve çıkar çatışması beyanları
makalede yoktu; dergi bunları istiyor.
**Durum:** DÜZELTİLDİ — hocanın verdiği yapay zekâ metni birebir eklendi.

**8. Yazar alanları hâlâ yer tutucu.**
`[AD SOYAD]`, `[DANISMAN AD SOYAD]`, `[E-POSTA]`, `[BOLUM]`, `[KURUM]`,
`[SEHIR]`, `[ULKE]` dolu değil; ORCID alanı hiç yok.
**Durum:** düzeltilmedi — ad, kurum ve ORCID bilgisi bende yok.

## Tutarlı çıkanlar (kontrol edildi, sorun yok)

- `sonuclar.csv`'deki beş katın ortalaması ve popülasyon standart sapması
  `sonuclar.tex`'teki makrolarla birebir aynı.
- Hep-aktif referansın teorik F1'i 2·1.262.695 / (2·1.262.695 + 250.055) =
  0,9099 ≈ makalede yazan 0,910.
- Dışarıda bırakılan örnek oranı 2.725.157 / 4.237.907 = %64,3 ≈ makaledeki
  \sonuc{veri.disarida}.
- Makaledeki hiçbir sayı elle yazılmamış; hepsi `\sonuc{}` makrosundan geliyor,
  PDF'te tek bir `??` yok.
- 20 kaynağın 20'si Crossref kaydıyla doğrulandı (başlık, yazar, yıl, dergi);
  hiçbiri geri çekilmemiş. İlk denemede iki DOI tahmini yanlış makaleye
  gidiyordu, ikisi de atıldı.
- Her `\ref` ve `\cite` karşılığını buluyor; TikZ akış diyagramı (Şekil 1) ve
  algoritma kutusu (Algorithm 1) yerinde ve metinde anılıyor.
