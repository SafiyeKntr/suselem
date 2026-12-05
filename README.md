# Turkuaz Havza · Uyduyla ölçülen su tasarrufuna katılım finansmanı

**Canlı prototip:** https://safiyekntr.github.io/suselem/

**Su yeraltında, birikim çiftçide kalsın.** Turkuaz Havza (eski adıyla SuSelem), Konya Kapalı Havzası'nda yeraltı suyunu korumak için kamu desteğini ekipman alımına değil, uydudan ölçülen gerçek su tasarrufuna bağlayan bir katılım finansmanı modelidir. Pilot bölge Karapınar–Ereğli ovasıdır.

## Model

1. **Ölç:** Uydu çiftçinin bütün tarlalarının sezonluk gerçek su tüketimini (evapotranspirasyon) ölçer. Ölçüm kuyuya değil tarlaya bakar; su ruhsatsız bir kuyudan gelse bile tüketim görünür, sahaya cihaz konmaz.
2. **Finanse et:** Vakıf Katılım, Tarım ve Orman Bakanlığı'nın su kısıtı havzalarında desteklediği bir ürünün (buğday, arpa, nohut, mercimek) bir kısmını hasattan önce peşin satın alır (selem) ve aynı dönemde bir alıcıya sabit fiyatla satar; aradaki fark bankanın kâr payıdır. Selem münavebe gereği o yıl ekilen hububat ya da baklagil tarlasında yapılır; çiftçinin ürün değiştirmesi şart değildir. Damla sulama ve güneş enerjili pompa 3–7 yıl taksitle satılır ya da kiralanır (murabaha, icara); bu finansmanın kâr payını kalkınma ajansı karşılar.
3. **Destekle:** Uydu tasarrufu doğrularsa kalkınma ajansı (pilotta Mevlana Kalkınma Ajansı) selemdeki kâr payını tasarruf oranında çiftçiye geri öder. Tasarruf bütün tarlalarda ölçüldüğü için pancar ve mısır tarlalarındaki kısıntılı sulama, akşam sulaması ve damla sulama da sayılır. Para aracı banka üzerinden, Kasım'da çiftçinin hesabına geçer. Ajansın bütçesini Sanayi ve Teknoloji Bakanlığı sağlar.

| Uydunun doğruladığı tasarruf | Ajansın ödediği (örnek oranlar) |
|---|---|
| %10'un altında | Ödeme yok |
| %10 | Kâr payının yarısı |
| %15 | Kâr payının dörtte üçü |
| %20 ve üzeri | Kâr payının tamamı |

Selem ve uydu ölçümü şartları sağlayan herkese açıktır. Ajans desteği ise bütçe kadar çiftçiye verilir: kontenjan Şubat'ta, tasarruf potansiyeline göre belirlenir (bitkinin ihtiyacından en çok fazla sulanan tarlalar önce). Bütçe aşılmaz, ceza yoktur.

## Prototipte ne var?

Telefonda bir uygulama gibi, bilgisayarda bir panel gibi çalışan web platformu. Aynı uydu ölçümünü dört kullanıcıya kendi işine göre gösterir:

| Ekran | Kim kullanır | Neler var |
|---|---|---|
| **Çiftçi** | Çiftçi ya da kooperatif danışmanı | Tarlalarının haritası (yakınlaştırma, gezinme, su tüketimi ya da uydu görüntüsü); selemle alınan peşin para, ajans desteği, elektrik tasarrufu; tasarruf oranı ve kademeler; selem sözleşmesi (ekim planı, ürün, alıcı, en yüksek destek, ekipman); sezon adımları; parseller; SMS; itiraz |
| **Banka** | Vakıf Katılım | Selem portföyü: çiftçi, ürün, selem tutarı, alıcı, doğrulanmış tasarruf, ajans desteğinin durumu; filtreler; kalkınma ajansı için etki raporu (su, elektrik, CO₂) |
| **Kalkınma ajansı** | Ajans program ekibi | *Şubat · Kontenjan:* yıllık bütçe, kademeli oranlar, tasarruf potansiyeline göre sıralı başvurular ve bütçe sınırı. *Kasım · Sonuç ve ödeme:* doğrulanan çiftçiler, kademe, ödenecek kâr payı, m³ başına maliyet, tek tek ya da toplu onay, nadas ve itiraz incelemesi |
| **Ova** | Kamu ve havza yönetimi | 2016–2026 su tüketimi haritası ("Su" katmanı kapatılınca uydu görüntüsü), tarlalar, obruklar, yıllar animasyonu, sulanan alan ve harcanan su grafikleri |

Çiftçi, Banka ve Kalkınma ajansı ekranlarında başlığın yanındaki **Sezon** seçiciyle 2019–2026 sezonları gezilebilir (seçilen sezon ekranlar arasında korunur; tasarruf hesabı önceki üç yıla dayandığı için ilk sezon 2019). Ova ekranında haritanın üstündeki yıl düğmeleriyle 2016–2026 arası gezilir ya da ▶ ile oynatılır. Ajans ekranında bütçeyi ya da kademeleri değiştirince kontenjan ve ödemeler anında yeniden hesaplanır.

## Veriler: hangisi gerçek, hangisi örnek?

**Gerçek (uydu ölçümü):**
- Landsat 8/9 termal görüntülerinden basitleştirilmiş SSEBop yöntemiyle hesaplanan gerçek su tüketimi (evapotranspirasyon), 1 Nisan–31 Ekim, 2016–2026; 298 açık uydu geçişi.
- Yükseklik düzeltmesi Copernicus DEM'den, referans buharlaşma ve yağış ERA5'ten (Open-Meteo).
- Uydu görüntüsünden otomatik bulunan 131 sulanan tarla ve koordinatları yayımlanmış 35 obruk.
- Birim: 1 mm su = dekar başına 1 ton = 1 m³.
- Haritada yakınlaşınca gelen yüksek çözünürlüklü uydu fotoğrafı: Esri World Imagery (Esri, Maxar, Earthstar Geographics); internet bağlantısı gerekir. Su tüketimi hesabı bu görüntüden değil, Landsat'tan yapılır.

**Örnek (prototip için):**
- Çiftçi adları ve 131 tarlanın 99 çiftçiye dağılımı; kooperatif, kadın ve genç çiftçi etiketleri.
- Ekim planı: her çiftçinin arazisinin %30–50'sinde bu yıl buğday, arpa, nohut ya da mercimek (selem bu kısımda); kalan tarlalarda şeker pancarı ve mısır.
- Selem sözleşmeleri: beklenen hasadın %60'ı (buğday 550, arpa 500, nohut 200, mercimek 180 kg/dekar), alıcı fiyatları (buğday 13.000 TL/ton, un fabrikası; arpa 12.000, TMO; nohut 50.000 ve mercimek 40.000, bakliyat fabrikası), %20 kâr payı. Ortalama selem, selem yapılan dekar başına yaklaşık 4.000 TL.
- Ajans bütçesi (4 milyon TL), kademeli oranlar ve ekipman bilgileri.
- Bitkinin su ihtiyacı: referans buharlaşma × 0,55 (kontenjan sıralaması için basit bir yaklaşım).

## Tasarruf nasıl hesaplanıyor?

- **Başlangıç noktası:** Her tarlanın önceki üç sezonunun ortalama tüketimi.
- **Karşılaştırma:** Tarla, 5 km içindeki komşu tarlalarla birlikte karşılaştırılır (fark-içinde-fark); böylece yağışlı ya da kurak yılın etkisi tasarruf sayılmaz. 5 km içinde 5'ten az tarla varsa tüketim o yılın referans buharlaşmasına göre düzeltilir; hiçbir çiftçi dışarıda kalmaz.
- **Tüm parseller birlikte:** Çiftçinin bütün tarlaları birlikte hesaplanır. Tasarruf oranı = düzeltilmiş tasarruf ÷ başlangıç tüketimi.
- **Durumlar:** Tasarruf doğrulandı (en az %10), tasarruf yok, nadas (yaz boyunca yeşermeyen parsel; inceleme), veri yok.
- **Elektrik:** 0,82 kWh/m³ × 4,94 TL/kWh (EPDK tarımsal sulama tarifesi, Nisan 2026). CO₂: 0,459 t/MWh.

Pilotta başlangıç noktası program duyurulmadan önceki üç yıldan bir kez hesaplanıp sabitlenecek; prototipte her sezon önceki üç yıldan hesaplanır.

## Klasörler

```
index.html          Canlı site (GitHub Pages bunu açar). Kod ve veri tek dosyada.
kaynak/
  index.html        Sayfa kodu: HTML + CSS + JavaScript (okunaklı hali)
  akis.svg          "Nasıl çalışır?" şeması: 6 taraf, 8 akış
  data.json         Uydu ölçümleri (sitede kullanılan kısım)
  build.py          kaynak/ dosyalarından kökteki index.html'i üretir
uydu/
  Turkuaz Havza_Karapinar_ET.ipynb   Uydu verisini üreten Google Colab not defteri
```

## Kendin üretmek istersen

**Uydu verisi:** `uydu/Turkuaz Havza_Karapinar_ET.ipynb` dosyasını Google Colab'da aç ve *Çalışma zamanı → Tümünü çalıştır* de. Yaklaşık 20–30 dakika sürer, hesap veya API anahtarı gerekmez (Microsoft Planetary Computer ve Open-Meteo açık verileri). Çıktı `suselem_karapinar.json` dosyasıdır; `kaynak/data.json` bu dosyanın sitede kullanılan kısmıdır.

**Site:** Kodu değiştirdikten sonra `python kaynak/build.py` çalıştır. Kökteki `index.html` yeniden üretilir; denemek için tarayıcıda açman yeterli. (`kaynak/index.html` tek başına açılmaz, veriyi yanındaki dosyadan okur.)

## Sınırlar

- Su tüketimi yöntemi henüz saha ölçümüyle kalibre edilmedi. Pilotta 20–30 kuyuya sayaç takılıp elektrik faturalarıyla karşılaştırılacak; 2027 deneme sezonunda destek ölçüme bağlanmayacak.
- Tarla sınırları uydu görüntüsünden otomatik çıkarıldı. Pilotta Çiftçi Kayıt Sistemi ve tapu kayıtları kullanılacak.
- Prototipteki sezonlar geçmiş yıllardır; o yıllarda program olmadığı için tasarruf eden çiftçi sayısı, programın yaratacağı etkiyi değil, doğal değişimi gösterir.
- Kademeli eşikler, kâr payı oranı ve kontenjan kuralları ön önerilerdir; MEVKA, Vakıf Katılım ve bankanın danışma komitesiyle kesinleşecektir.

## Lisans

Bkz. [LICENSE](LICENSE).
