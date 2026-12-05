# Zeyond Games · web sitesi

Zeyond Games'in kurumsal sitesi: **https://zeyondgames.com**

Sade HTML, CSS ve biraz JavaScript ile yazılmış statik bir site. Dosyayı
değiştirip `main` dalına gönderdiğinizde GitHub Pages siteyi bir iki dakika
içinde kendiliğinden günceller (Actions sekmesindeki **Deploy site**
iş akışı). Devlog sayfalarını Jekyll üretir; bilgisayarınıza bir şey
kurmanız gerekmez.

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| `index.html` | Sayfanın tüm içeriği: Hexafield girişi, stüdyo, iletişim |
| `style.css` | Renkler, yazı tipleri ve tüm görünüm. Renkler en üstte `:root` içinde |
| `js/main.js` | Dil düğmesi, mobil menü, kapalı test penceresi |
| `404.html` | Olmayan bir adrese girilince açılan sayfa |
| `img/` | Logo, ikonlar, paylaşım görseli (`og.jpg`), ekip fotoğrafları |
| `CNAME` | Alan adı (`zeyondgames.com`). **Silmeyin**, yoksa domain bağlantısı kopar |
| `.github/workflows/deploy.yml` | Siteyi kurup yayınlayan iş akışı (devlog yazılarını private arşivden alır) |
| `devlog/index.html` | Devlog liste sayfası. Yazıları kendiliğinden listeler |
| `_layouts/` | Devlog sayfalarının şablonları (üst çubuk, yazı düzeni) |
| `_config.yml` | Jekyll ayarları |
| `img/devlog/` | Devlog yazılarındaki görseller |

## Devlog

Devlog yazıları **bu repoda durmaz**. Bu repo public olduğu için yazılar
private `ZeyondGames/zeyond-devlog` reposunda tutulur; nasıl yazı
ekleneceği o reponun README'sinde.

Site her kurulduğunda (`main`'e her gönderimde, her saat başı ve elle)
**Deploy site** iş akışı arşivden yalnızca **son 7 günün** yazılarını
(bugün ve önceki 6 gün, İstanbul saati) alır, siteyi kurar ve yayınlar.
Daha eski yazılar arşivde kalır; ne sitede ne bu repoda ne de geçmişinde
bulunur.

Bu repoya asla `_posts/` klasörü ya da yazı dosyası commit etmeyin: public
bir repoda commit edilen her şey geçmişte okunabilir kalır.

Kurulumun çalışması için iki ayar gerekir (bir kez yapılır):

- **Settings → Pages → Source:** GitHub Actions
- **Settings → Secrets and variables → Actions:** `DEVLOG_DEPLOY_KEY`
  secret'ı. Bu, `zeyond-devlog` reposuna **yalnızca okuma** yetkisiyle
  eklenmiş deploy key'in gizli (private) anahtarıdır.

Bir yazı yayınlanmadıysa **Actions** sekmesinde Deploy site çalışmasına
bakın. Kırmızı çarpı varsa hata mesajı orada yazar (genellikle yazının üst
bilgisindeki `---` bölümünde bir yazım hatası ya da eksik secret).

GitHub, 60 gün boyunca hiç commit gelmeyen public repolarda saatlik
zamanlamayı kendiliğinden durdurur. Öyle olursa Actions sekmesinden iş
akışını yeniden etkinleştirin; yoksa eski yazılar listeden düşmez.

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

**Sitede ne yazmıyoruz:** Oyun hâlâ çok değişiyor. Kesin olanlar yalnızca
kamera (izometrik) ve tür (shooter). RPG, souls-like, open world, roguelike
gibi tür etiketleri, platform takvimleri ve oyun görselleri bilerek sitede
yok. Bunları eklemeden önce ekipçe karar verin.

**Yeni ekip üyesi eklemek:** "Kişi kartları" yorumunun altındaki bir
`<li class="kisi ...">` bloğunu kopyalayın. Fotoğrafı `img/ekip/` içine
kare ve yaklaşık 720×720 piksel olarak koyun.

**Görsel eklerken:** Büyük fotoğrafları siteye koymadan önce küçültün
(genişlik 1400 pikseli geçmesin). Büyük dosyalar siteyi yavaşlatır.

## Bilgisayarda önizlemek

`index.html` dosyasına çift tıklayıp tarayıcıda açmanız yeterli. Devlog
sayfaları bilgisayarda bu şekilde açılmaz; onları yayınlandıktan sonra
sitede görürsünüz.

## Lisans

Açık kaynak değildir. Ayrıntılar için [LICENSE](LICENSE).
