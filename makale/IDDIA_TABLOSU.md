# İddia Tablosu — EEM4011 Makale Planı

**Makaledeki tablo numaraları (24.12.2026 ek deneyler sonrası):** Tablo 1 = literatür karşılaştırması, Tablo 2 = Notation, Tablo 3 = Settings, Tablo 4 = kat bazlı F1, Tablo 5 = tüm kurallar (sabit katsayı), Tablo 6 = katsayısı eğitimden seçilen kurallar, Tablo 7 = karar sayıları, Tablo 8 = ikinci veri setine aktarım, Tablo 9 = başlangıç gecikmesi.

**Hedef dergi:** Biomedical Signal Processing and Control (Elsevier, `elsarticle`)
**Yedek dergi:** IEEE Sensors Journal (IEEE, `ieeetran`)
**Veri seti:** UCI EMG Data for Gestures, DOI `10.24432/C5ZP5C`, CC BY 4.0 — 72 kayıt, 36 kişi, 8 kanal, 1 kHz
**Kod:** https://github.com/3rcayan-prog/EEM4011-EMG-Projesi

---

## Tek cümlelik katkı — üç biçim

**1. Yöntem odaklı**
On 72 eight-channel forearm sEMG recordings from 36 participants (UCI EMG Data for Gestures), thresholding the channel-averaged 200-sample RMS envelope at the resting mean plus three standard deviations, with the threshold estimated only from training participants, separated active from resting samples on unseen participants with a sample-wise F1 score of 0.987 ± 0.007 under 5-fold subject-wise cross-validation.

**2. Protokol odaklı**
Under a 5-fold subject-wise protocol in which no participant appears in both the training and the test set, a training-free multi-channel RMS envelope threshold reached a sample-wise rest/activity F1 score of 0.987 ± 0.007 across 36 participants, while a threshold on one rectified, unsmoothed channel reached 0.708 ± 0.039.

**3. Karşılaştırma odaklı**
On one public eight-channel forearm sEMG dataset and under subject-wise folds, a training-free channel-averaged RMS envelope threshold separated rest from activity more accurately than both a single-channel amplitude threshold and an always-active predictor, and we report the class imbalance that limits what the F1 score alone can establish.

---

## İddia tablosu

| # | İddia | Kanıt | Şekil / Tablo | Durum |
|---|---|---|---|---|
| 1 | 8 kanal RMS zarfı eşiklemesi, görülmemiş kişilerde hem penceresiz tek kanal eşiklemesini hem hep-aktif tahmini geçer. Yumuşatma ve kanal ortalaması tek başlarına da kazancın çoğunu verir (dengeli doğruluk 0.768 → 0.904 ve 0.916; ikisi birlikte 0.978). | 5 katlı GroupKFold test F1: 0.987 ± 0.007 / 0.708 ± 0.039 / 0.910 ± 0.004 (kat bazında 0.980–0.999), n = 5 kat, 36 kişi | Tablo 4, 5, Şekil 3 | **var** |
| 2 | F1 tek başına dinlenme tespitini nitelemez; değerlendirme kümesi aktif sınıfa doğru dengesizdir. | Hep-aktif: F1 0.910, dengeli doğruluk 0.500, MCC 0. Önerilen: F1 0.987, dengeli doğruluk 0.978, MCC 0.929. Kişi 30'da F1 0.933 iken özgüllük 0.412 | Tablo 5 | **var** |
| 3 | Eşiğin aynı kayıttan seçilmesi (örneklem içi), kişi bazlı testten daha iyimser sonuç verir. | Şu an yalnız kişi 01'de örneklem içi F1 = 1.000 var. Gereken deney: 36 kişinin tamamında örneklem içi ve kişi bazlı F1'in aynı kişiler üzerinde yan yana hesaplanması | Yeni tablo | yapılacak |
| 4 | Yöntem, hareket başlangıcını (onset) protez kontrolü için anlamlı bir gecikmeyle tespit eder ve yayımlanmış bir eşikleme yöntemiyle aynı katlarda karşılaştırılabilir. | Gereken deney: `class` geçişlerinden gerçek onset anı, zarfın eşiği ilk aşması tespit anı; gecikme ms cinsinden, kaçırılan olay sayısı ayrıca. Aynı katlarda yayımlanmış bir yöntem (TKEO tabanlı ya da çift eşik) yeniden koşulacak; kaynağı DOI'li seçilecek. Pencere nedenselliği (`center=False`) bu deneyde zorunlu | Tablo 5, 6, 9 | **var** (iddia 6 ve 10 ile yapıldı) |

| 5 | Katsayı eğitim kişilerinden seçildiğinde yumuşatılmış tek kanal önerilen kurala yaklaşır; kanal ortalamasının ek kazancı küçüktür. | Dengeli doğruluk 0.950'ye karşı 0.979; kişi bazında fark 0.028, %95 aralık 0.003–0.065, p = 0.004, 24/36 kişide önerilen daha iyi | Tablo 6 | **var** |
| 6 | Solnik 2010 dedektörü yayımlanan katsayılarıyla bu cihaza ve başka kişilerin eşiğine aktarılamaz. | Dengeli doğruluk (8 kanal) 0.824, TKEO ile 0.567; katsayı seçilince 0.918 ve 0.861. Verinin düşük etkin örnekleme hızı nedeniyle TKEO'nun genel olarak kötü olduğu anlamına gelmez | Tablo 5, 6 | **var** |

| 7 | UCI'de öğrenilen eşik hiç değişmeden ikinci veri setinde 306 yeni kişide çalışır. | Dengeli doğruluk 0.890; orada 306 kişiden öğrenilen eşik 0.892 | Tablo 8 | **var** |
| 8 | Başkalarından alınan eşik, kişinin 25 s'lik kendi dinlenme kalibrasyonundan ortalamada iyidir. | 0.890'a karşı 0.853; fark 0.037, %95 aralık 0.026–0.048, 176/306 kişide daha iyi. Kasılma içeren kalibrasyon denenmedi | Tablo 8 | **var** |
| 9 | Eşik için yaklaşık on kişi yeter. | N = 10: ortanca 0.862 (0.823–0.876); N = 306: 0.870 | Metin (3.8) | **var** |
| 10 | Nedensel 200 ms pencere başlangıcı ortanca 125 ms gecikmeyle bulur. | 38.250 hareket; %92,5 bulundu, %7,4 zaten açık, %0,1 kaçtı | Tablo 9 | **var** |

(İddia 4, iddia 6 ve 10 ile tamamlandı.)

**Kanıtı "yapılacak" olan iddia sayısı: 1** (iddia 3; makalede geçmiyor)

---

## Kapsam ve dürüstlük notları

- `class 0` (işaretsiz geçiş) F1 hesabının dışındadır; `class 1` dinlenme, `class 2–7` aktif sayılmıştır.
- UCI'de örnek bazlı aktif/dinlenme ayrımı ölçülür; hareket başlangıç gecikmesi yalnız ikinci veri setinde ölçüldü.
- Tıbbi ya da tanısal iddia yoktur. "novel", "robust", "efficient" gibi kanıtsız sıfat kullanılmamıştır.
- Kat sonuçları aynı eğitim verisini paylaştığı için bağımsız değildir; bu Limitations'a yazılacaktır.
- 5 kat, eşleştirilmiş testin verebileceği en küçük p değerini 0,0625'te tutar. Rehberin önerdiği çözüm uygulanacak: her test kişisi için bir sonuç satırı (n = 36).

---

## Katkı düzeyi değerlendirmesi

Hedef derginin son iki yılından okunan üç makale:

1. **Decomposition of non-stationary surface electromyography signals using motor unit amplitude range model** — BSPC, Cilt 127 Kısım A, 1 Kasım 2026, makale no 111147, DOI `10.1016/j.bspc.2026.111147`
   *Katkı:* Durağan olmayan sEMG sinyallerinde motor ünite aktivasyon örüntülerinin, genlik aralığı modeli ve kör kaynak ayrıştırma çerçevesiyle kestirilebilirliğini gösteriyor.

2. **Research on feature enhancement algorithms for electromyographic signals under vibration disturbance for gesture intent recognition** — BSPC, Cilt 126 Kısım B, 15 Ekim 2026, makale no 110880, DOI `10.1016/j.bspc.2026.110880`
   *Katkı:* Titreşim bozucusu altında bozulan sEMG sinyalleri için, öznitelik düzeyinde otomatik kodlayıcıyla yeniden yapılandırmaya dayanan bir öznitelik güçlendirme zinciri öneriyor.

3. **Evaluation of multi-channel EMG for enhancing control in mobility assistive devices using neck/shoulder movement classification** — BSPC, Cilt 112 Kısım A, Şubat 2026, makale no 108506, DOI `10.1016/j.bspc.2025.108506`
   *Katkı:* Az sayıda elektrotla çok sayıda güvenilir kontrol komutu üretme problemini, 29 sağlıklı katılımcı ve bir hareket kısıtlı katılımcıda boyun/omuz hareketi sınıflandırmasıyla ele alıyor.

*(Aşağıdaki değerlendirme 3.12.2026'da, ek deneylerden ve ikinci veri setinden önce yazıldı; 24.12.2026'da iddia 4–10'un deneyleri tamamlandı.)*

**Değerlendirme:** Bu çalışmanın şu anki katkısı, yukarıdaki üç makalenin katkı düzeyinin **altında kalmaktadır**. Üçü de ya yeni bir sinyal modeli kuruyor, ya gürültü/bozucu altında yeni bir işlem zinciri öneriyor, ya da yeni bir kullanım senaryosunda çok kanallı bir kontrol problemi çözüyor. Bu çalışmada ise tek bir açık veri seti üzerinde, bilinen bir eşikleme kuralı uygulanmaktadır; özgün olan kısım yöntemin kendisi değil, kişi bazlı sızıntısız değerlendirme protokolüdür.

**Büyütme kararı:** İddia 2, 3 ve 4 bu nedenle deney planına alınmıştır. Katkıyı taşıyacak asıl unsur, iddia 4'teki onset gecikmesi ölçümü ve yayımlanmış bir yöntemle aynı katlarda yapılacak karşılaştırmadır; iddia 2 ise mevcut sonucun fazla iyimser okunmasını engelleyecektir. Bunlar tamamlanmazsa yedek dergi hedef yapılacaktır.
