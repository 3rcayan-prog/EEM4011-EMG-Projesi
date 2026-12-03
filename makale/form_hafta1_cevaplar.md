# EEM4011 Makale Planı · Hafta 1/5 — Form Cevapları (taslak)
Son teslim: 27 Kasım 2026 Cuma 23:59

## Öğrenci numaranız
→ SEN YAZACAKSIN

## Bölüm A

### Geçici İngilizce başlık ve özetiniz
**Title:** Leakage-free subject-wise evaluation of eight-channel RMS envelope thresholding for forearm sEMG rest/activity detection

**Abstract:** Separating muscle activity from rest in surface electromyography (sEMG) is a common pre-processing step for gesture recognition and human–machine interfaces. Simple amplitude thresholds are often tuned and tested on the same recording, which can overestimate performance. This study evaluates a training-free detector on the public UCI EMG Data for Gestures set, which contains 72 eight-channel forearm recordings from 36 participants. A single envelope is computed as the mean across channels of a 200-sample moving root-mean-square (RMS) window. A threshold equal to the mean plus three standard deviations of the envelope during labelled rest (class 1) is estimated only from training participants and applied to unseen participants under 5-fold subject-wise cross-validation (GroupKFold). Samples labelled as gestures (classes 2–7) are treated as active, and unlabelled transition samples (class 0) are excluded from scoring. The detector reached a sample-wise F1 score of 0.987 ± 0.007 across folds, compared with 0.708 ± 0.039 for a single-channel rectified-amplitude threshold and 0.910 ± 0.004 for a trivial always-active predictor. The results indicate that a multi-channel RMS envelope with a rest-based threshold generalises across participants on this dataset. Onset latency and transition samples remain to be evaluated.

### Hedef derginizin adı
→ Öneri: Biomedical Signal Processing and Control (Elsevier) [KONTROL: scienceaijournal aracında Q1 ve kapsam uygun görünüyor mu?]

### Yedek derginizin adı
→ Öneri: Sensors (MDPI) [KONTROL: Q1/Q2]

### Hedef derginin LaTeX sınıfı
→ elsarticle (Elsevier), hedef BSPC kalırsa

### Dergi kartınız (her satır kılavuzdan)
→ Kılavuz metni gerekiyor (sciencedirect otomatik erişime kapalı). Kılavuzu yapıştırınca doldurulacak.

### Yazar kılavuzu sayfasının linki
→ https://www.sciencedirect.com/journal/biomedical-signal-processing-and-control/publish/guide-for-authors [KONTROL: tarayıcıda açılıyor mu?]

### Overleaf okuma linkiniz
→ SEN (Share → Anyone with the link → Viewer). Hazır değilse: yok

### Dergi aramanız
→ Aracı çalıştırdıysan "Pre-Check & Journal Finder ile", çalıştırmadıysan "Henüz yapmadım"

## Bölüm B

### Tek cümlelik katkınız (İngilizce)
→ makale/IDDIA_TABLOSU.md içindeki cümle

### İddia tablonuz
1. 8-channel RMS envelope threshold beats single-channel threshold and always-active on unseen subjects | GroupKFold test F1 0.987 ± 0.007 vs 0.708 ± 0.039 vs 0.910 ± 0.004 | Tablo 1, Şekil 3 | var
2. In-sample threshold selection is more optimistic than subject-wise testing | only subject 01 in-sample F1 = 1.000; need all 36 subjects side by side | Tablo 2 | yapılacak
3. Result is insensitive to window length and k | window {50,100,200,400} × k {2,3,4,5} sweep inside training folds | Şekil 4 | yapılacak
4. Comparable to a published activation detector under the same protocol | implement a published method (e.g., TKEO + threshold) with DOI source | Tablo 1 new row | yapılacak

### Kanıtı "yapılacak" olan iddia sayısı
→ 3

### IDDIA_TABLOSU.md GitHub linki
→ https://github.com/3rcayan-prog/EEM4011-EMG-Projesi/blob/main/makale/IDDIA_TABLOSU.md (dosya push edildikten sonra; dal adı main değilse düzelt)

## Öz denetim
Yalnız doğru olanları işaretle. Şu an kesin doğru olan:
- [x] Her iddianın karşısında benim sayım ya da şeklim var ya da "yapılacak" yazıyor; tıbbi iddia yok.
Diğerleri: dergi kapsamını kontrol edip kılavuzu okuyunca, Overleaf derleyince işaretle.
"Katkım üç makalenin katkı düzeyinde" satırı büyük olasılıkla doğru değil (aşağıdaki nota bak).

## Bu haftanın durumu
→ Dergi kartı ve Overleaf bitmediyse: "Yarım kaldı"

## Bu hafta en çok neye takıldınız?
→ "Dergi ya da kılavuz"

## Dürüst not: katkı düzeyi
Tek veri seti ve sabit eşikli RMS zarfı, Q1 bir dergideki güncel makalelerin katkı düzeyinin büyük olasılıkla altında kalıyor. Formun önerdiği büyütme yolları, iddia 3 ve 4'teki deneyler ile ikinci bir açık veri seti (ör. NinaPro) eklemek. Bunlar yapılamazsa yedek dergi hedef yapılmalı.
