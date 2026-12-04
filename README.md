# SuSelem · Uyduyla ölçülen su tasarrufuna finansman ve ödül

**Canlı prototip:** https://safiyekntr.github.io/suselem/

SuSelem, Konya Karapınar–Ereğli ovasında yeraltı suyunu korumak için tasarlanmış bir katılım finansmanı modelidir:

1. **Ölç:** Uydu her tarlanın bir sezonda gerçekten ne kadar su harcadığını ölçer. Tarlaya cihaz takılmaz.
2. **Finanse et:** Banka ürünü hasattan önce peşin satın alır (selem). Çiftçi ekim döneminde nakde ulaşır.
3. **Ödüllendir:** Ödül fonu, uyduyla doğrulanan her ton su tasarrufu için çiftçiye ödeme yapar. Ödül istenirse bankadaki taksitten düşülür.

## Prototipte ne var?

Telefonda ve bilgisayarda çalışan, dört rolün kendi ekranını gördüğü bir platform:

| Ekran | Ne gösteriyor |
|---|---|
| **Çiftçi** | Sezon kazancı (ödül + pompa elektriği tasarrufu), sezon adımları, tarlaların haritası, parseller, SMS bildirimi, itiraz |
| **Banka** | Selem portföyü, çiftçi listesi ve filtreler, yeşil kira sertifikası için yatırımcı etki raporu |
| **Ödül fonu** | 1. aşama (pilot): herkese sabit fiyat, bütçe ve ödeme onayı. 2. aşama: teklif usulü; ucuz teklifler önce kabul edilir, bütçe bitince alım durur |
| **Ova** | 2016–2026 su tüketimi haritası, tarlalar, obruklar, sulanan alan ve su hacmi grafikleri |

Sağ üstteki **Sezon** seçiciyle 2019–2026 arasındaki yıllar gezilebilir.

## Veriler: hangisi gerçek, hangisi örnek?

**Gerçek (uydu ölçümü):**
- Landsat 8/9 termal görüntülerinden basitleştirilmiş SSEBop yöntemiyle hesaplanan gerçek su tüketimi (evapotranspirasyon), 1 Nisan–31 Ekim, 2016–2026.
- Yükseklik düzeltmesi Copernicus DEM'den, referans buharlaşma ve yağış ERA5'ten (Open-Meteo).
- Uydu görüntüsünden otomatik bulunan 131 sulanan tarla ve koordinatları yayımlanmış 35 obruk.
- Birim: 1 mm su = dekar başına 1 ton.

**Örnek (prototip için):**
- Çiftçi isimleri ve 131 tarlanın 99 çiftçiye dağılımı.
- Selem tutarı (dekar başına 4.750 TL), ekipman bilgileri ve 2. aşamadaki teklifler.

## Ödül nasıl hesaplanıyor?

- Tarlanın bu sezonki suyu, kendi önceki 3 yılıyla ve 5 km içindeki komşu tarlalarla karşılaştırılır (fark-içinde-fark). Böylece yağışlı yılın etkisi tasarruf sayılmaz.
- 5 km içinde yeterli komşu tarla yoksa hava etkisi referans buharlaşmayla düzeltilir. Böylece hiçbir çiftçi dışarıda kalmaz.
- Ödül, ölçülen tasarrufun %80'i üzerinden ödenir (pilotta 3 TL/ton). Pompa elektriği tasarrufu ölçülen suyun tamamı üzerinden hesaplanır (0,82 kWh/ton × 4,94 TL/kWh).
- Teklif usulünde (2. aşama) çiftçi kendi istediği fiyatı alır, ama sadece gerçekten ölçülen tasarruf kadar: ödeme = en az(ölçülen, söz verilen) × teklif fiyatı.

## Klasörler

```
index.html          Canlı site (GitHub Pages bunu açar). Kod ve veri tek dosyada.
kaynak/
  index.html        Sayfa kodu: HTML + CSS + JavaScript (okunaklı hali)
  akis.svg          "Nasıl çalışır?" akış şeması
  data.json         Uydu ölçümleri (sitede kullanılan kısım)
  build.py          kaynak/ dosyalarından kökteki index.html'i üretir
uydu/
  SuSelem_Karapinar_ET.ipynb   Uydu verisini üreten Google Colab not defteri
```

## Kendin üretmek istersen

**Uydu verisi:** `uydu/SuSelem_Karapinar_ET.ipynb` dosyasını Google Colab'da aç ve *Çalışma zamanı → Tümünü çalıştır* de. Yaklaşık 20–30 dakika sürer, hesap veya API anahtarı gerekmez (Microsoft Planetary Computer ve Open-Meteo açık verileri). Çıktı `suselem_karapinar.json` dosyasıdır. `kaynak/data.json` bu dosyanın sitede kullanılan kısmıdır; NDVI haritaları, yükseklik katmanı ve eski renkli görüntüler dosyayı küçültmek için çıkarıldı.

**Site:** Kodu değiştirdikten sonra şunu çalıştır:

```
python kaynak/build.py
```

Bu komut kökteki `index.html`'i yeniden üretir. Yerelde denemek için dosyayı tarayıcıda açman yeterli.

## Sınırlar

- Su tüketimi yöntemi henüz saha ölçümüyle kalibre edilmedi. Pilotta 20–30 kuyuya sayaç takılıp elektrik faturalarıyla karşılaştırılacak.
- Tarla sınırları uydu görüntüsünden otomatik çıkarıldı. Pilotta ÇKS ve tapu kayıtları kullanılacak.
- %80, 5 km, 550 ton/dekar gibi eşikler tasarım kararlarıdır ve pilotta ayarlanacaktır.

## Lisans

Bkz. [LICENSE](LICENSE).
