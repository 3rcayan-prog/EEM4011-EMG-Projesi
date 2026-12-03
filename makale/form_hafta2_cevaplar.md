# EEM4011 Makale Planı · Hafta 2/5 formu — cevap taslağı
Son teslim: 4 Aralık 2026 Cuma 23:59
Formun bu haftaki içeriği planın 1. haftasıdır: A) dergi kartı, B) iddia tablosu.

## Öğrenci numaranız
→ SEN YAZACAKSIN

---

## Bölüm A — Hedef dergi ve yazar kılavuzu

### Geçici İngilizce başlık
Leakage-free subject-wise evaluation of eight-channel RMS envelope thresholding for forearm sEMG rest/activity detection

### Geçici İngilizce özet (211 kelime)
Separating muscle activity from rest in surface electromyography (sEMG) is a common pre-processing step for gesture recognition, prosthesis control and human-machine interfaces. Amplitude thresholds are often set and tested on the same recording, which can make reported performance optimistic. This study evaluates a training-free detector on the public UCI EMG Data for Gestures set: 72 eight-channel forearm recordings from 36 participants, sampled at 1 kHz. A single envelope is formed as the across-channel mean of a 200-sample moving root-mean-square window. The threshold is the mean plus three standard deviations of the envelope during labelled rest (class 1); it is estimated only from training participants and applied to unseen participants under 5-fold subject-wise cross-validation (GroupKFold). Samples labelled as gestures (classes 2-7) are counted as active, and unlabelled transition samples (class 0) are excluded from scoring. Across folds the detector reached a sample-wise F1 score of 0.987 +/- 0.007, against 0.708 +/- 0.039 for a single-channel rectified-amplitude threshold and 0.910 +/- 0.004 for an always-active predictor. The high score of the always-active predictor shows that the retained samples are strongly imbalanced towards activity, so F1 alone does not characterise rest detection. Onset latency, sensitivity to window length and threshold coefficient, and comparison with a published activation detector under the same folds are not yet evaluated.

### Hedef derginizin adı
Biomedical Signal Processing and Control (Elsevier) — Q1, abonelik yolu ücretsiz

### Yedek derginizin adı
IEEE Sensors Journal (IEEE) — Q1, abonelik yolu ücretsiz

### Hedef derginin LaTeX sınıfı
elsarticle

### Dergi kartınız
→ makale/DERGI_KARTI.md dosyasındaki tablo

### Yazar kılavuzu sayfasının linki
https://www.sciencedirect.com/journal/biomedical-signal-processing-and-control/publish/guide-for-authors

### Overleaf okuma linkiniz
→ SEN YAZACAKSIN. Share → Turn on link sharing → "Anyone with this link can VIEW" linkini kopyala (overleaf.com/read/... ile başlar). Düzenleme/davet linki GÖNDERİLMEZ.

### Dergi aramanız
Pre-Check & Journal Finder ile (tier tahmini: Tier 1 %7, Tier 2 %76, Tier 3 %69). Hedef ve yedek dergi, Journal Lookup ile Q1 ve abonelik yolu ücretsiz olduğu doğrulanarak seçildi.

---

## Bölüm B — Katkı cümlesi ve iddia tablosu

### Tek cümlelik katkınız (İngilizce)
→ makale/IDDIA_TABLOSU.md içindeki 3 numaralı (karşılaştırma odaklı) biçim

### İddia tablonuz
→ makale/IDDIA_TABLOSU.md

### Kanıtı "yapılacak" olan iddia sayısı
3

### IDDIA_TABLOSU.md GitHub linki
https://github.com/3rcayan-prog/EEM4011-EMG-Projesi/blob/main/makale/IDDIA_TABLOSU.md

---

## Öz denetim (yalnız doğru olanı işaretle)
- [x] Her iddianın karşısında kendi sayım ya da şeklim var ya da "yapılacak" yazıyor; tıbbi iddia yok.
- [x] Dergi kartımın her satırını, yapay zekâ politikası dahil, kılavuzdan okudum.
- [x] Projem hedef derginin kapsamına giriyor; dergide yağmacı işareti yok.
- [ ] İskelet Overleaf'te hatasız derleniyor; okuma linkimin izni Viewer.  ← linki düzeltince işaretle
- [ ] Katkım indirdiğim üç makalenin katkı düzeyinde.  ← İŞARETLEME. Katkı düzeyi şu an altında; gerekçesi IDDIA_TABLOSU.md sonunda yazılı.

## Bu haftanın durumu
→ Overleaf okuma linki düzeltilince "Tamamlandı"; düzeltilmezse "Yarım kaldı"

## Bu hafta en çok neye takıldınız?
→ "Dergi ya da kılavuz" (hedef dergi IEEE Sensors Journal'dan BSPC'ye taşındı; gerekçe: derginin son iki yıldaki sEMG makaleleri donanım ya da çok modlu füzyon katkısı taşıyor, bu çalışma ise algoritma ve doğrulama protokolü çalışması)
