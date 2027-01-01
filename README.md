# Zeyond Games · web sitesi

Zeyond Games'in kurumsal sitesi: **https://zeyondgames.com**

Sade HTML, CSS ve biraz JavaScript ile yazılmış statik bir site. Dosyayı
değiştirip `main` dalına gönderdiğinizde GitHub Pages siteyi bir iki dakika
içinde kendiliğinden günceller. Devlog sayfalarını GitHub'ın yerleşik
Jekyll'ı üretir; bilgisayarınıza bir şey kurmanız gerekmez.

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| `index.html` | Sayfanın tüm içeriği: Hexafield girişi, stüdyo, iletişim |
| `style.css` | Renkler, yazı tipleri ve tüm görünüm. Renkler en üstte `:root` içinde |
| `js/main.js` | Dil düğmesi, mobil menü, kapalı test ve hakkımızda pencereleri |
| `404.html` | Olmayan bir adrese girilince açılan sayfa |
| `img/` | Logo, ikonlar, paylaşım görseli (`og.jpg`), ekip fotoğrafları |
| `CNAME` | Alan adı (`zeyondgames.com`). **Silmeyin**, yoksa domain bağlantısı kopar |
| `_posts/` | Sitede görünen devlog yazıları |
| `devlog/index.html` | Devlog liste sayfası. Yazıları kendiliğinden listeler |
| `_layouts/` | Devlog sayfalarının şablonları (üst çubuk, yazı düzeni) |
| `_config.yml` | Jekyll ayarları |
| `img/devlog/` | Devlog yazılarındaki görseller |

## Devlog

Tüm devlog yazıları ve günlük versiyon notları private
`ZeyondGames/zeyond-devlog` reposunda durur; yazı biçimi o reponun
README'sinde.

Bu repo public olduğu için buraya yalnızca **tanıtım yazıları** konur
(`_posts/`). Yayınlanan yazılar sitede kalır; her yazının bir kopyası
arşive de eklenir. Teknik ayrıntı içeren versiyon notları buraya asla
commit edilmez: public bir repoda commit edilen her şey geçmişte
okunabilir kalır.

Bir yazı yayınlanmadıysa **Actions** sekmesine bakın. Kırmızı çarpı varsa
hata mesajı orada yazar (genellikle üstteki `---` bölümünde bir yazım
hatası).

## Sık yapılacak değişiklikler

**Bir metni değiştirmek:** `index.html` içinde metni bulun. Her metin iki
dilde yan yana yazılıdır; ikisini de güncelleyin:

```html
<p lang="tr">Türkçe metin</p>
<p lang="en">English text</p>
```

**Sosyal medya linki eklemek:** `index.html` içinde "Sosyal medya" yorumunu
bulun. YouTube satırını kopyalayın, `href` ve `aria-label` değerlerini ve
`<svg>` ikonunu yeni hesapla değiştirin.

**Sitede ne yazmıyoruz:** Hexafield'ın tanımı bilim kurgu, robotik shooter ve
aksiyon RPG. Oyun izometrik değil, öyle yazmayın. Souls-like, open world,
roguelike gibi başka tür etiketleri, platform takvimleri ve oyun görselleri bilerek sitede
yok. Bunları eklemeden önce ekipçe karar verin.

**Yeni ekip üyesi eklemek:** "Kişi kartları" yorumunun altındaki bir
`<li class="kisi ...">` bloğunu kopyalayın. Fotoğrafı `img/ekip/` içine
kare ve yaklaşık 720×720 piksel olarak koyun. Aynı kişiyi `<head>` içindeki
arama motoru etiketine (`application/ld+json`) de ekleyin; kişi sayısını
da orada güncelleyin.

**Kurucular nasıl yazılır:** Kartlarda ve arama motoru etiketinde unvan
yalnızca "Co-founder / Kurucu ortak". Özgeçmişler ve LinkedIn / ArtStation
bağlantıları yalnızca menüdeki Hakkımızda penceresinde (`id="hakkinda"`)
durur. Oradaki `data-nosnippet`, metnin Google sonuçlarında görünmesini
engeller; silmeyin.

**Görsel eklerken:** Büyük fotoğrafları siteye koymadan önce küçültün
(genişlik 1400 pikseli geçmesin). Büyük dosyalar siteyi yavaşlatır.

## Bilgisayarda önizlemek

`index.html` dosyasına çift tıklayıp tarayıcıda açmanız yeterli. Devlog
sayfaları bilgisayarda bu şekilde açılmaz; onları yayınlandıktan sonra
sitede görürsünüz.

## Lisans

Açık kaynak değildir. Ayrıntılar için [LICENSE](LICENSE).
