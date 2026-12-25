# K1 — Tutarlılık denetimi (1. çalıştırma, 24.12.2026)

Karşılaştırılanlar: `EEM4011_EMG_Projesi.ipynb` (kod ve çıktılar), `sonuclar.csv`, `veri_ozeti.csv`,
`IDDIA_TABLOSU.md`, literatür tablosu (`comparison-muscle-activity-detection.csv`, `literature-comparison.pdf`)
ve makale. Aynı gün yazılan ilk sürüm eksik ve kısmen yanlıştı; bu dosya onun yerine geçer.

| # | Tutarsızlık | Düzeltme |
|---|---|---|
| 1 | Discussion, özet ve Conclusion farkın tamamını kanal ortalamasına bağlıyordu ("differ in nothing else"). Kodda baseline `channel1.abs()`: hem tek kanal hem PENCERESİZ. | Düzeltildi: kazanç iki adımın birleşik etkisi; Limitations'a "Baseline" maddesi eklendi. |
| 2 | Results ve Discussion: "false negatives … more than two orders of magnitude". 10.880 / 199 ≈ 55. | Düzeltildi: "more than fifty". |
| 3 | Baseline'ın hep-aktif referansın altında kalması "bilgi taşımıyor" diye yorumlanıyordu; aktif sınıf F1'i doğru bilinen dinlenmeyi saymaz. | Düzeltildi (Methods, Results, Discussion, özet). |
| 4 | Algorithm 1 F1'i kişi başına hesaplıyordu; kod kattaki tüm test örneklerini birlikte puanlıyor. | Düzeltildi. |
| 5 | Örnekleme hızı "bildirilmemiş" deniyordu. Lobov 2018 1 kHz yazıyor; Pizzolato 2017 ve Phinyomark 2018 Myo için 200 Hz bildiriyor. | Düzeltildi: ikisi de yazıldı, Limitations güncellendi. |
| 6 | Lobov 2018'de 37 gönüllü, dağıtılan veri setinde 36 kişi. | Düzeltildi: Methods'ta belirtildi. |
| 7 | Introduction "daha önce incelenmedi" diyordu; Chen 2026 kişi bazlı 5 katta sabit eşiği de karşılaştırıyor. | Düzeltildi: iddia kaldırıldı, çalışma Tablo 1'e girdi. |
| 8 | Literatür tablosundaki çalışmalar makalede yoktu. | Düzeltildi: ilgili ikisi (Chang 2026, Wang 2026) kullanıldı; kalan dokuzu eşik tabanlı tespitle ilgili olmadığı için alınmadı. |
| 9 | UCI veri seti kaynağında yazar sırası ve yıl yanlıştı. | Düzeltildi: Krilova ve ark., 2018. |
| 10 | İddia tablosundaki tablo numaraları ve bir DOI eksik/yanlıştı. | Düzeltildi: kat sonuçları Tablo 4; DOI 10.1016/j.bspc.2025.108506. |
| 11 | Yapay zekâ beyanı yalnız LaTeX hatası düzeltmeyi anıyor; İngilizce metni de yapay zekâ taslakladı. | DEĞİŞTİRİLMEDİ: hocanın verdiği metin aynen kullanıldı, durum formda hocaya bildirildi. |
| 12 | Üç sınıf sayısının toplamı 4.237.907, Colab toplamı 4.237.908. | Düzeltildi: farkın nedeni etiketi boş (NaN) tek satır (kişi 34, 97144 ms). Methods'a yazıldı; kat skorlarını üç basamakta değiştirmiyor. |

## 2. çalıştırma (24.12.2026, ek deneylerden sonra)

- Veri UCI'den yeniden indirildi; beş katın baseline, hep-aktif ve önerilen F1 değerleri `sonuclar.csv` ile üç basamakta birebir aynı çıktı.
- "İki adım ayrı denenmedi", "özgüllük/dengeli doğruluk/MCC verilmedi", "yayımlanmış yöntem koşulmadı" cümleleri özet, Results, Discussion, Limitations ve Conclusion'dan kaldırıldı; yerlerine `deney.py` sonuçları girdi.
- Tablo numaraları değişti: Tablo 5 = tüm kurallar (sabit katsayı), Tablo 6 = katsayısı eğitimden seçilen kurallar, Tablo 7 = karar sayıları.
- Yazar listesi altı kişi ve ORCID'lerle güncellendi. Açık kalan: diğer beş yazarın CRediT rolleri ve kurum teyidi.

## 3. çalıştırma (24.12.2026, ikinci veri setinden sonra)

- EMG-EPN-612 (10.5281/zenodo.4421500) eklendi: `deney2.py`, sonuçlar `epn_*.csv`. Yeni Tablo 8 (aktarım) ve Tablo 9 (gecikme).
- "Gecikme ölçülmedi", "tek veri seti", "işaretsiz bölge puanlanmadı" cümleleri yeni sonuçlara göre güncellendi. UCI etiketleri kasılmadan ortanca 800 ms sonra başladığı için gecikme yalnız ikinci veri setinde ölçüldü.
- Discussion'daki "kısa bir dinlenme kaydı çözüm olabilir" önerisi ikinci veri setinde doğrulanmadı; kaldırıldı.
- Başlık, özet, Conclusion, highlights ve kaynakça (25 kaynak) güncellendi.

## 4. çalıştırma: son denetim (24.12.2026)

- 26 kaynağın tamamı kayıtlarla karşılaştırıldı (23'ü Crossref, 3'ü DataCite): başlık, yazar, yıl, cilt, sayfa uyuşuyor; Crossref'tekilerin hiçbirinde geri çekme ya da düzeltme bildirimi yok.
- Atıf cümleleri kaynakların özeti ya da tam metniyle karşılaştırıldı; uyuşmayan çıkmadı.
- Makaledeki 394 değer kişi ve kat bazlı CSV'lerden yeniden hesaplandı; hata yok. Ön bölme ve sınıf sayıları ham veriden yeniden üretildi.
- Eklendi: ReactEMG (10.48550/arXiv.2506.19815). Aynı veri setinde kalibrasyonsuz çalışan öğrenilmiş bir model; yenilik cümlesi buna göre daraltıldı.
- Düzeltildi: şema açıklaması, örnekleme aralığı ifadesi, dinlenme açıklamasının kesinliği.

## 5. çalıştırma (25.12.2026)

- Kaynak sayısı 26'dan 33'e çıktı; yeni yedi kaynağın kaydı doğrulandı (6'sı Crossref, 1'i arXiv). Colot 2026'nın yalnız özeti okunabildi, diğer altısının tam metnine bakıldı. En yakın çalışma Scherrer 2026 Giriş, Tablo 1 ve Discussion'a girdi.
- Özet tek paragraf oldu, altyazılar kısaltıldı, atıf/şekil/tablo bağlantıları tıklanabilir yapıldı; Tablo 2 ve 3 artık metinde anılıyor.
- Madde 11 kapandı: yapay zekâ beyanı gerçek kullanıma göre yeniden yazıldı (hocanın verdiği metnin yerine geçti), araç sürümleri eklendi, Şekil 1 altyazısına not kondu.
- CRediT rolleri ilk yazarın bildirdiği bilgiye göre yazıldı. Sonuç sayılarının hiçbiri değişmedi.
