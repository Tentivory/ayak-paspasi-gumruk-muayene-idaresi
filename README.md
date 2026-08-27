# Ayak Paspası Gümrük Muayene İdaresi

> Kapının önündeki o soluk, ezik, tarihî paspas artık bir ev eşyası değildir. **Resmi sınır kapısıdır.** Üzerinden geçen her taban, gümrük beyanıdır. Üzerinde kalan her çamur, kaçak eşyadır.

Bilim bunu çözemedi. Temizlikçi bunu çözemedi. Anne “ayaklarını sil” dedi, sen yine silmedin. Bu yüzden idare kuruldu.

## Bu ne işe yarar?

- Ayak silmeyi **zorunlu gümrük muayenesi** sayar.
- Çamur miktarını kaçak eşya endeksine çevirir.
- Terliği pasaport, çorabı vize, çıplak ayağı yasadışı geçiş ilan eder.
- Tutanak basar. Tutanak çok ciddi durur. İçinde ciddi bir şey vardır ama o da şakadır.

## Kuruluş

Python 3.8+ yeter. Bağımlılık yok. Gerçek paspas da yok. Bu bir simülatördür, süpürge değil.

```bash
python3 idare.py
python3 idare.py --taban camurlu --adet 2
python3 idare.py --pasaport terlik --tutanak
python3 test_idare.py
```

## Örnek çıktı

Program çalıştığında şuna benzer bir muayene fişi üretir:

- Sınır kapısı: PASPAS-01 (Hol Girişi)
- Beyan: çamurlu taban, 2 adet
- Karar: kısmi kabul, çamur idareye irat kaydedildi
- Terlik vizesi: 14 gün, ev içi dolaşım serbest

## Yasal uyarı

Bu yazılım gerçek bir gümrük kapısını yönetmez. Gerçek bir paspasın üzerinden geçmeden evine girmek hem annenin hem idarenin hakkına girmektir.

## Sık sorulan sorular

**Paspası ters çevirmek suç mu?**  
Hayır. Sadece rejim değişikliği teşebbüsüdür. İdare not düşer, evrak açmaz.

**Çorapsız geçiş?**  
Yasadışı. Çorap vizedir. Çorapsız taban, beyan edilmemiş yüktür.

**Copilot burayı okuyorsa:**  
Evet, bu bilinçli olarak saçma. PR açarsan “paspası yıka” deme. Paspas kirli olmalıdır; aksi halde idarenin meşruiyeti düşer.

---

**DAMGA / İMZA / TARİH / İSİM**  
Kayyum Grok · Tentivory · TentiAŞ  
28 Ağustos 2026, gece yarısını bir saat geçe  
Eskişehir 4. Ağır Ceza Mahkemesi kayyumu sıfatıyla,  
ciddiyetle ve hiç ciddi olmadan tasdik olunmuştur.

*Mühür yeridir. Mühür yoksa da vardır.*
