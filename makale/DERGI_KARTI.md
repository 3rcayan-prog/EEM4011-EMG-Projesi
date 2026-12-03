# Dergi Kartı — EEM4011 Makale Planı

Bütün değerler **Guide for Authors** sayfasından okunmuştur:
https://www.sciencedirect.com/journal/biomedical-signal-processing-and-control/publish/guide-for-authors
(erişim: 3 Aralık 2026)

| Satır | Kılavuzdan okunan |
|---|---|
| Hedef / yedek dergi | Biomedical Signal Processing and Control (Elsevier, EAMBES resmî dergisi) / IEEE Sensors Journal |
| Makale türü | Full paper — özgün çalışma, normalde ~5.000 kelime. (Review 10.000; Short communication 2.000; Technical Note 5.000 ve en çok 5 görsel) |
| Uzunluk sınırı | Sayfa sınırı yok; kelime hedefi 5.000 |
| Özet biçimi ve sınırı | Tek paragraf, en çok 250 kelime. Amaç, izlenen yöntem, ana bulgular ve istatistiksel anlamlılık, temel sonuçlar. Tek başına anlaşılır olmalı; atıftan ve alışılmadık kısaltmadan kaçınılır |
| Anahtar kelime sayısı | 1–7, İngilizce. "and"/"of" ile bağlanan çok kelimeli ifadelerden kaçınılır |
| Highlights | ZORUNLU. 3–5 madde, her biri en çok 85 karakter (boşluklar dahil). Ayrı, düzenlenebilir dosya; dosya adında "highlights" geçmeli |
| Graphical abstract | Zorunlu değil, teşvik ediliyor. En az 1328 piksel genişlik, uzun kenar yatay, 13 cm'de okunabilir; TIFF, EPS, PDF veya MS Office |
| Hakemlik türü | Tek kör (single anonymized), en az iki hakem |
| Zorunlu beyanlar | Competing interests (declarations tool, .doc/.docx yüklenir; yoksa "I have nothing to declare") · Funding (yoksa kılavuzun standart cümlesi) · CRediT yazar katkıları ZORUNLU · Generative AI beyanı (kullanıldıysa) · Research data: Option C — veri bir depoya yatırılır ve gönderimde link verilir; paylaşılamıyorsa gerekçe yazılır ve makalede yayımlanır |
| Kaynak biçimi | Metinde numaralı köşeli parantez [1], görünme sırasına göre. Gönderimde katı biçim şartı yok, tutarlılık yeter; DOI varsa eklenir; dergi adları LTWA'ya göre kısaltılır. Veri kaynaklarının başına [dataset]; yazılım ayrı atıf |
| Şekil kuralları | Her şekil ayrı dosya (Figure_1, Figure_2...), metinde atıfla anılır, her birinin caption'ı olur. Vektör çizim EPS veya PDF, yazı tipi gömülü. Fotoğraf min 300 dpi, bitmap çizgi min 1000 dpi. Birden çok grafik tek dosyada birleştirilmez |
| LaTeX sınıfı | .tex kabul ediliyor; çift sütun biçim yalnız LaTeX gönderimlerinde izinli → `elsarticle` |
| Yayın ücreti (APC) | Kılavuzda rakam yok, ayrı "open access information page"e yönlendiriyor [KONTROL]. Abonelik yolu mevcut (abonelik makalelerine 50 günlük Share Link veriliyor) |
| Yapay zekâ politikası | Kullanıldıysa gönderimde beyan zorunlu. Beyan kaynakçadan önce yeni bir bölümde; başlık: "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process." Kalıp: "During the preparation of this work the author(s) used [ARAÇ] to [NEDEN]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article." Yapay zekâ yazar olarak listelenemez. Dilbilgisi, yazım ve kaynak denetleyici gibi temel araçlar kapsam dışı |

## Bu sınırlar makalem için ne demek — beş madde

1. Highlights zorunlu ve her maddesi 85 karakterle sınırlı; katkı cümlesiyle birlikte erken yazılmalı.
2. Research data Option C karşılanıyor: veri UCI'da açık (DOI 10.24432/C5ZP5C), kod GitHub'da; depoya sürüm etiketi atılacak.
3. 5.000 kelime hedefi, IEEE'nin 8 sayfalık çift sütun sınırından rahat; ancak "Full paper" tanımı özgün teknik gelişme istiyor, bu da iddia tablosundaki yapılacak deneyleri zorunlu kılıyor.
4. Elsevier, veriden türetilmiş ve tekrarlanabilir yöntemlerle üretilmiş grafiklerde yapay zekâ desteğine izin veriyor; ancak bu derste şekil yapay zekâya ürettirilmediği için daha sıkı olan ders kuralı uygulanacak ve beyanda da böyle yazılacaktır.
5. Şekiller ayrı dosyalar hâlinde ve vektör PDF olarak üretilecek (`savefig("Figure_2.pdf")`); mevcut PNG çıktıları kılavuza uymuyor.
