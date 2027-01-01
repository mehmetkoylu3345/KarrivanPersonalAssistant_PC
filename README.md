# Karrivan Personal Assistant (Windows)

Groq ile çalışan kişisel asistan. Komutu yazabilir ya da söyleyebilirsin.

## Kurulum (telefondan)

1. Depoya bütün `.py` dosyalarını, `requirements.txt`, `karrivan.ico` ve `README.md`'yi yükle.
2. Derleme ayarı `.github/workflows/build.yml` dosyasıdır.
3. Actions bitince Releases sayfasından `Karrivan.exe`'yi indir.
4. İlk açılışta Ayarlar'dan Groq anahtarını gir.

Ayarlar ve sohbet `%APPDATA%\MEM-PC` klasöründe durur.

## Kısayollar

| Tuş | Ne yapar |
|---|---|
| Ctrl+Alt+M | Sesli komutu başlat / durdur (değiştirilebilir) |
| Ctrl+Alt+K | Küçük asistan penceresi |
| Ctrl+1…9, Esc | Ayarlar penceresinde sayfa geç / kapat |

## Ne yapabilir, ne demelisin

### Bilgisayar kontrolü

| Komut | Ne yapar |
|---|---|
| `chrome aç / chrome kapat` | Program açar ya da kapatır (Başlat menüsünde de arar) |
| `sesi aç / sesi kıs / sesi kapat` | Ses |
| `müziği duraklat, sonraki şarkı` | Medya |
| `bilgisayarı kilitle / uyut / kapat / yeniden başlat` | Güç (kapatma onay ister) |
| `masaüstünü göster, pencereyi kapat` | Pencereler |
| `pil kaç, ram kullanımı, disk durumu, ip adresim` | Sistem bilgisi |

### Yazı ve dosya

| Komut | Ne yapar |
|---|---|
| `dikte başlat … dikte bitir` | Konuştuğunu açık pencereye yazar |
| `yaz: merhaba` | Tek seferlik yazma |
| `masaüstünde fatura dosyasını bul` | Arar; sonra `1. aç`, `1. özetle` |
| `dosyayı özetle` | txt, pdf, docx özeti |
| `çevir: … / panoyu çevir` | Çeviri |
| `metni düzelt` | Kopyaladığın metni düzeltir |
| `toplantı notu çıkar` | Kopyaladığın dökümden not |
| `eposta yaz toplantı ertelendi` | Taslak açar, göndermez |

### Planlama

| Komut | Ne yapar |
|---|---|
| `10 dakika sonra su içmemi hatırlat` | Hatırlatıcı |
| `takvime ekle 30.12 15:00 diş / takvim / takvimden sil 1` | Yerel takvim |
| `pomodoro başlat / odak 45` | Çalışma süresi |
| `sabah özeti` | Tarih, hava, namaz, hatırlatıcılar |
| `hava nasıl, namaz vakitleri` | Şehir ayarlardan seçilir |
| `alışveriş listesine süt ekle / listeler` | Listeler |
| `harcama: 150 market / bu ay harcamalarım` | Masraf defteri |
| `günlüğe yaz: … / günlüğü oku` | Günlük |
| `hatırla … / neler hatırlıyorsun` | Hafıza |

### Otomasyon

| Komut | Ne yapar |
|---|---|
| `rutin ekle işe başla: chrome, not defteri` | Rutin tanımlar; adını söyleyince çalışır |
| `rutin zamanla işe başla 09:00` | Her gün çalıştırır |
| `rutinler / rutin sil işe başla` | Liste ve silme |
| `telefonumu bul` | Telefonda alarm çalar |
| `telefonu ara: yemek hazır` | Telefonu arar |
| `19:00 e-posta taslağı hazırla` | Saatinde telefonu arayıp onay ister |

### Asistan ayarları

| Komut | Ne yapar |
|---|---|
| `kişilik normal / pasif / agresif / küfürcü / anne` | Konuşma tarzı |
| `cinsiyet erkek / kadın / yok` | Anne modunda hitap |
| `yerel model llama3.2 / yerel model kapat` | Ollama ile internetsiz sohbet (Groq anahtarı kayıtlı kalmalı) |
| `oturum özeti` | Açık kalma süresi ve bugünkü komutlar |
| `işlem günlüğü / işlem günlüğünü temizle` | Komut geçmişi |
| `ayar yedeği al / ayar yedeğini yükle` | Belgeler klasörüne yedek |
| `güncelleme kontrol` | Yeni sürüm |
| `video fikri: … / video açıklaması: …` | İçerik yazımı |

## Klasör, ayar, görev ve e-posta

| Komut | Ne yapar |
|---|---|
| `masaüstünü düzenle` / `indirilenleri düzenle` | Onay alıp dosyaları türüne göre klasörler; kısayollara dokunmaz |
| `düzenlemeyi geri al` | Son taşınanları eski yerine koyar |
| `karanlık mod aç` / `karanlık mod kapat` | Windows teması |
| `wifi ayarları`, `bluetooth ayarları`, `ses ayarları`, `ekran ayarları` | İlgili ayar sayfasını açar |
| `görev ekle 20:00 teknoloji haberlerini özetle` | Her gün o saatte internette arayıp sonucu yazar |
| `görevler` / `görev sil 1` | Listeler, siler |
| `toplantı kaydını özetle` | Ses dosyasını (en fazla 25 MB) yazıya döker, not çıkarır |
| `e-posta bağla` | Gmail, Yandex, Yahoo ya da iCloud (uygulama şifresiyle) |
| `e-postaları özetle` | Son 10 e-postayı yalnızca okuyup özetler |
| `e-posta bağlantısını sil` | Kayıtlı bağlantıyı kaldırır |

Görevler yalnızca Karrivan açıkken çalışır; saati 60 dakikadan fazla geçmişse o gün atlanır.

**Gizlilik:** Görev metni, ses kaydı ve (onay verirsen) e-posta metinleri Groq'a gönderilir. E-posta şifresi Windows'ta şifreli saklanır; şifreyi sohbete yazma.

## Gizlilik ve yayın güvenliği

| Komut | Ne yapar |
|---|---|
| `gizlilik modu aç` / `kapat` | Yapay zekâ servislerine veri göndermez; sohbet için yerel model gerekir, sesli komut çalışmaz |
| `gönderim günlüğü` / `gönderim günlüğünü temizle` | Neyin, ne zaman, nereye gönderildiği (içerik kaydedilmez) |
| `yayın kalkanı aç` / `kapat` | E-posta, pano, dosya, takvim, harcama gibi komutları engeller; OBS yayını açıkken kendiliğinden çalışır |
| `gizle` ya da Ctrl+Alt+G | Pencereleri küçültür, mikrofonu kapatır, adında "güvenli" ya da "mola" geçen sahneye geçer |
| `pano koruması aç` / `kapat` | Panodaki IBAN, kart ve TC kimlik numarasını 60 saniye sonra siler (şifreleri tanıyamaz; Win+V geçmişini ayrıca kapat) |
| `belge temizle` | jpg, png, pdf, docx, xlsx, pptx dosyasının üst verisi silinmiş kopyasını çıkarır |
| `yayın öncesi kontrol` | Açık mesaj ve şifre programlarını ve panoyu kontrol eder |
| `yerel döküm` | Ses kaydını bilgisayarda yazıya çevirir; ilk kullanımda yaklaşık 500 MB model iner |

Yapay zekâya giden sohbet metinlerinde e-posta, IBAN, kart, cep telefonu ve 11 haneli kimlik numaraları gizlenir. Resim ve ses kayıtları maskelenemez. Hava durumu, güncelleme ve telefon bağlantısı gizlilik modunda da çalışır.

## Okul modu

Ders başlatırken **sınıf (1–12)** ve **zorluk (kolay, orta, zor)** dokunarak seçilir; cevaplar, quiz ve özet buna göre hazırlanır.

Ana penceredeki **🏫 Ders** düğmesiyle klavyesiz kurulup başlatılır. Kurulumda iki telefonun günlük kodu doğrulanmadan hiçbir şey kaydedilmez. Kod ve süre dokunmatik sayı tuşlarıyla girilir.

| Komut | Ne yapar |
|---|---|
| `okul modu kur` | Öğretmen ve müdür anahtarlarını bir kez gösterir; telefonda **Araçlar → Okul kodu** ekranına girilir |
| `ders başlat` | Ders/konu ve süre sorar; ders penceresi açılır |

**Ders sırasında:** Karrivan sohbeti de açıktır; dersle ve okulla ilgili sorulara, ders planı ve quiz isteklerine yardım eder, bilgisayar komutu çalıştırmaz. Yalnızca Karrivan ve Google Chrome kullanılabilir; başka bir program öne gelirse küçültülür. Masaüstündeki **Dersler** klasörüne konan PDF'ler ders penceresindeki **📂 Dersler** düğmesinden Chrome'da açılır.

**Süre bitince:** sohbet kapanır, ekran kilitlenir, Windows tuşu, Alt+Tab, Alt+F4 engellenir. O günün öğretmen ya da müdür koduyla açılır. Tahta kapatılıp açılırsa Windows oturumu açılınca ders ya da kilit sürer.

**Sınırlar:** bu bir Windows kilidi değildir. Ctrl+Alt+Del ve Görev Yöneticisi engellenemez, program açılana kadar birkaç saniye boşluk olur, güvenli mod ya da başka Windows hesabı kilidi atlar, saat değiştirilebilir. Chrome'da internet ve başka dosya açma (Ctrl+O) serbesttir. Kod gün boyu aynıdır. Öğrenci adı ya da numarası yazma.

## Ayarlar

**Ayarlar** düğmesi 7 sayfalık menüyü açar: Genel bakış, Genel ve görünüm, Yapay zekâ, Ses ve dinleme, Telefon ve Offhand, Özellikler, Gizlilik ve güvenlik. Üstteki kutudan ayar arayabilir (Ctrl+F), Ctrl+S ile kaydedebilirsin.

## Ekrandaki soruları cevaplama

`ekranı oku` ya da `ekrandaki soruları cevapla` yaz; onay verince Karrivan kendi penceresini gizleyip ekranın görüntüsünü alır. Özel soru için: `ekranı oku: 3. soruyu açıkla`. Okul modunda ders penceresindeki **🖥 Ekrandaki soru** düğmesini kullan.

Görüntü Groq'a gider ve maskelenemez. Gizlilik modu ya da yayın kalkanı açıkken çalışmaz. Cevaplar yanlış olabilir; kontrol et. İzin verilmeyen sınavlarda kullanma.

## 👥 Modlar

Ana penceredeki **👥 Modlar** düğmesi ya da `modlar` komutu: büyük yazı, görme desteği, esnaf, saha ustası, öğrenci, ofis, aile. Listeler yalnızca bu bilgisayarda tutulur. Ekran ve resim okuma yapay zekâya gider, maskelenemez ve yanlış okuyabilir.

## Bilgisayardan arama

`telefondan Ayşe ara`, `Ayşe'yi ara` ya da `telefondan 05xx... ara`. Telefonda **🧰 Araçlar → 📞 PC'den arama** ekranında dinlemeyi aç.

## Arkadaş

“Senin arkadaşın yok mu” diye sor. Adını sen koyarsın. Sohbeti yapay zekâ servisine gider.

Arkadaşını bir kez çağırdıktan sonra **mesaj kutusunun üstünde** küçük haliyle durur ve yazışmalara tepki verir; dokununca sohbet açılır. `arkadaşını gizle` / `arkadaşını göster`.

## Telefondan yönetme

1. Bilgisayar: Ayarlar → Telefon bağlantısı → izni aç, Kaydet, kodu not al.
2. Telefon: Ayarlar → Bilgisayarım → kodu gir → **Bağla ve dene**.
3. Menüden pano, dosya gönderme/alma, hafıza ve liste eşitleme, OBS kumandası kullanılır.

Dosya gönderme 2 MB'a kadardır. İki tarafta "Wi-Fi ile dosya" açıksa aynı ağda telefondan bilgisayara 30 MB olur. Bilgisayardan alınacak dosyayı `İndirilenler\Karrivan\Gonder` klasörüne koy.

Güvenlik: komutlar şifrelenir; eşleşme kodunu şifre gibi sakla.

## Yayın komutları

| Komut | Ne yapar |
|---|---|
| `mola veriyorum` / `molaya çıkıyorum` | Mikrofonu kapatır, adında "mola" geçen sahneye geçer |
| `döndüm` / `mola bitti` | Eski sahne ve mikrofon durumuna döner |
| `işaretle` | Kayıt/yayın süresini `Belgeler\Karrivan-isaretler.txt` dosyasına yazar |
| `yayına hazırlan` | "başla" sahnesine geçer, mikrofonu kontrol eder, `yayın` rutinini çalıştırır |
| `yayın sağlığı aç` / `kapat` | Kare düşmesi ya da yüksek işlemci kullanımında uyarır |
| `efekt alkış` / `efektler` | `Belgeler\Karrivan\Sesler` klasöründeki `.wav` dosyasını çalar |
| `klip al` | OBS tekrar tamponunu kaydeder (Ayarlar → Çıkış'ta açık ve başlatılmış olmalı) |

## Yayıncı araçları

Yayın açılınca başlık/kategori hatırlatması, yayında her saat su ve mola hatırlatması kendiliğinden gelir (OBS WebSocket açık olmalı).

| Komut | Ne yapar |
|---|---|
| `bölüm listesi` | `işaretle` kayıtlarından YouTube zaman damgaları (panoya) |
| `seri gta 6 %90` / `seriler` | Bölüm sayar, sonraki başlığı önerir |
| `karakter notu: …` / `karakterim ne yapmıştı` | Rol karakteri defteri (`karakter defterini sil`) |
| `konu ekle: …` / `sıradaki konu` / `konular` | Sohbet yayını konu kartları |

## OBS kontrolü

### Kurulum (bir kez)

1. [OBS Studio](https://obsproject.com) 28 veya daha yeni bir sürüm kur (WebSocket içinde gelir).
2. OBS'te **Araçlar → WebSocket Sunucu Ayarları**'nı aç.
3. **WebSocket sunucusunu etkinleştir** kutusunu işaretle. **Kimlik doğrulama** açık kalsın.
4. Port 4455 kalabilir. **Uygula → Tamam**.
5. Karrivan şifreyi ve portu OBS'in ayar dosyasından kendisi okur; bir yere yazman gerekmez.
6. OBS açıkken Karrivan'da `obs durum` yazıp bağlantıyı dene.

Mikrofon komutu için OBS'te **Ayarlar → Ses → Mikrofon/Yardımcı Ses** seçili olmalı.

### Komutlar

| Komut | Ne yapar |
|---|---|
| `obs durum` | Kayıt ve yayın açık mı |
| `obs sahneler` | Sahneleri listeler |
| `obs sahne <ad>` | Sahne değiştirir |
| `obs kayıt başlat` / `obs kayıt durdur` | Kayıt |
| `obs mikrofon` | Mikrofonu açar / kapatır |
| `obs yayın başlat` / `obs yayın durdur` | Yayın (başlatma onay ister) |

Telefondan: bilgisayar menüsü → **OBS kumandası**. Telefondan yayın başlatılamaz.

### Kick ve YouTube

OBS'te **Ayarlar → Yayın** bölümünden platformunu seç ve yayın anahtarını gir. Yayın anahtarını kimseyle paylaşma ve ekranda gösterme. OBS'in yerleşik ayarı tek bir hedefe yayın yapar; iki platforma aynı anda yayın için ek bir eklenti gerekir ve platform kurallarını kontrol etmelisin.

### Sorun olursa

- *Bağlanılamadı:* OBS açık mı, sunucu etkin mi kontrol et.
- *Şifre kabul edilmedi:* WebSocket ayarında **Uygula**'ya basıp OBS'i yeniden başlat.
