01  /  UX-001

# Evrensel Ürün, İş Akışı ve
UI/UX Mühendisliği Standardı

Universal Product, Workflow & UX Engineering Standard

Sürüm 3.1  |  11 Aralık 2026  |  Ana referans

Amaç: Her dijital üründe görevin doğru, güvenli, anlaşılır, erişilebilir ve verimli tamamlanmasını sağlamak. Görsel tutarlılık, işlevsel doğruluk ve kanıtlanmış kullanılabilirlik birlikte değerlendirilir.

# Kapsam ve bağlayıcılık

Web, masaüstü, iOS, Android, dokunmatik terminaller ve üretilen PDF/Excel belgeleri. Sektör, marka ve uygulama teknolojisinden bağımsızdır. İnsan geliştiriciler, tasarımcılar, test ekipleri ve yapay zekâ kodlama ajanları için ortak sözleşmedir.

ZORUNLU: uygulanabilir her kural karşılanır. ÖNERİ: aksi gerekçelendirilebilir tasarım varsayılanı. UYGULANMAZ: kapsam dışı olduğu kanıtlanır. Kural kimlikleri test ve istisna kayıtlarında kullanılır.

# Doküman mimarisi

| Katman | İçerik |
| --- | --- |
| 1 · Evrensel çekirdek | Ürün/görev analizi, Flow First, etkileşim, veri bütünlüğü, erişilebilirlik ve kalite kapısı. |
| 2 · Platform profilleri | Web, masaüstü, iOS, Android, terminal ve belge kuralları. |
| 3 · Ürün profili | Marka, tema, iş alanı, roller, iş kuralları, dil ve ölçülebilir hedefler. Ayrı bir ek olarak yönetilir. |
| 4 · Kanıt ve yönetişim | Test matrisi, istisna kaydı, sürüm yönetimi ve yayın onayı. |

# İçerik haritası

02 Kaynaklar • 03 Aşama kapıları • 04 Ürün ve görev analizi • 05 Akış sözleşmesi • 06 Etkileşim ve prototip • 07 Kanıt ve bağımsız denetim • 08 Görsel sistem • 09 Bileşenler • 10 İşlem bütünlüğü • 11 Durumlar • 12 Platformlar • 13 Erişilebilirlik • 14 Veri ve belgeler • 15 Kalite kapısı • 16 Yönetişim • 17 Kaynaklar • 18 Ek şablonlar

Bu metin kuruluş içi uygulama standardıdır; bağımsız sertifika veya hukuki uygunluk beyanı değildir.

02  /  UX-001

# Kaynaklar ve karar sırası

Farklı türde kaynaklar birbiriyle karıştırılmadan ortak bir çerçeveye dönüştürülür.

| Kaynak / tür | Uygulama yaklaşımı |
| --- | --- |
| ISO 9241-110:2020 [1] Uluslararası standart | Göreve uygunluk, kendini açıklama, beklentilerle uyum, öğrenilebilirlik, kontrol, hatalara dayanıklılık ve kullanıcı katılımı. |
| Nielsen 10 [2] Sezgisel değerlendirme | Durumu göster; kullanıcı dili; kontrol ve geri dönüş; tutarlılık; hata önleme; tanıma; verimlilik; sadelik; hata çözümü; yardım. |
| SAP Fiori [3] Tasarım sistemi | Rol ve görev odaklı iş listeleri, ana liste–detay, özetten ayrıntıya geçiş, bağlamsal iş akışları. |
| Fluent 2 [4] Tasarım sistemi | Semantik tokenlar, bileşen anatomisi, durumlar ve uygun yoğunluk; masaüstü ve web için referans. |
| Apple HIG [5] Platform kılavuzu | iOS yerel gezinme, dokunma, güvenli alan, metin ölçekleme ve yardımcı teknolojiler. |
| Android / Material [7–8] Platform kılavuzu | Android doğal geri davranışı, uyarlanabilir düzen, dokunma hedefleri ve yardımcı teknolojiler. |
| WCAG 2.2 [6] Web standardı | Web için tüm uygulanabilir A ve AA başarı kriterleri; tam sayfa ve bütün süreç kapsamı. |
| WCAG2ICT [9] Bilgilendirici W3C notu | Web dışı yazılım ve belgelerde WCAG ilkelerinin uyarlanması; tek başına resmi uygunluk standardı değildir. |

# CORE-01 · Çelişki çözüm sırası

1. Yasal zorunluluklar, erişilebilirlik, güvenlik ve veri doğruluğu.  2. Görev başarısı, veri kaybının önlenmesi, kullanıcı kontrolü.  3. Platformun doğal davranışı.  4. Bileşen ve tema tutarlılığı.  5. Görsel tercih.

Üst sıradaki gereksinim alt sıradaki tercihle geçersiz kılınamaz. Güvenlik ve erişilebilirlik çatışıyor görünüyorsa ikisini birlikte karşılayan alternatif tasarlanır; istisna ile uygunluk iddia edilmez.

03  /  UX-001

# Flow First · Aşama kapıları

Tasarım, doğrulanmış görevin sonucudur. Aşağıdaki kapılar zorunludur; önceki kapı geçmeden sonraki aşamanın çıktısı onaylanamaz. Düşük riskli değişiklikte kayıtlar kısa olabilir, kapılar atlanamaz.

| Kapı / aşama | Zorunlu çıktı ve geçiş koşulu |
| --- | --- |
| G0 · Ürünü anla | Kapsam, kullanıcı/rol, görev, kaynak sürümü ve başarı ölçütü kayıtlı. Kritik belirsizlikler çözülmüş. |
| G1 · Mevcut akışı çıkar | Kaynaklarla izlenebilir AS-IS akış, veri ve yetki bağımlılıkları, durumlar; uygulama ile doküman farkları kayıtlı. |
| G2 · Hedef akışı doğrula | TO-BE akış, iş kuralları, otomasyon, gerekli kullanıcı kararları, alternatif ve hata yolları doğrulanmış. Yeni işlev ayrı onaylı. |
| G3 · Etkileşimi tasarla | Ekran/eylem envanteri, geçiş sözleşmesi, erişilebilir alternatifler ve gereksiz adım denetimi tamamlanmış. |
| G4 · Arayüzü oluştur | Platform profili, tema, bileşen ve durum matrisi uygulanmış; her ekran doğrulanmış göreve bağlı. |
| G5 · Prototip / uygulama | İşlevsel akış, doğru koşullarda geçiş, simülasyon ayrımı ve kaynak izlenebilirliği test edilmiş. |
| G6 · Denetim ve teslim | Beklenen/gerçekleşen sonuçlar, negatif testler, erişilebilirlik, görsel inceleme ve bağımsız denetim kaydı mevcut. Yayın için gerçek sistem kanıtı şart. |

# PF-01 · Geçiş disiplini

Her kapı GEÇTİ, KALDI veya DOĞRULAMA BEKLİYOR olarak kaydedilir. Uygulanmayan alt kriter gerekçelendirilir. Kritik belirsizlikte tasarım yalnız “taslak” olabilir; onaylı çıktı sayılmaz. Keşif amaçlı taslak her aşamada yapılabilir; “taslak” etiketi taşır, onay veya uygulama kanıtı sayılmaz. Kaynak, kural veya kapsam değişince ilgili kapı ve bağımlı kapılar yeniden açılır.

03  /  UX-001

# Risk sınıfı ve onay sorumluluğu

Kapılar her değişiklikte geçerlidir; kaydın derinliği ve onaylayan sayısı riske göre değişir.

# PF-28 · Risk sınıfı

| Sınıf | Ölçüt (en yüksek eşleşme geçerlidir) | Zorunlu kayıt |
| --- | --- | --- |
| Düşük | Metin, görsel veya yerleşim düzeltmesi; akış, veri, yetki ve iş kuralı değişmez. | Ek A kısa kaydı; G0–G6 tek sayfada. |
| Orta | Yeni ekran veya geçiş, form, doğrulama ya da hata yolu değişikliği. | Ek A + etkilenen geçişler (Ek B) ve kanıt (Ek C). |
| Yüksek | Kimlik, yetki, ödeme, hukuki sonuç, kişisel veya biyometrik veri, geri alınamaz işlem; yeni ürün. | Bölüm 07 teslim kaydının tamamı ve bağımsız denetim. |

Sınıf belirsizse bir üst sınıf uygulanır. Sınıf ve gerekçesi kayda yazılır.

# PF-29 · Onay sorumluluğu

| Kapı | Onaylayan rol |
| --- | --- |
| G0 – G2 | Ürün sahibi ve iş kuralı yetkilisi. |
| G3 – G4 | Tasarım sorumlusu; yüksek riskte ayrıca ürün sahibi. |
| G5 – G6 | Test sorumlusu; yüksek riskte ayrıca güvenlik ve veri koruma sorumlusu. |

Rollerin kişi karşılıkları ürün profilinde kayıtlıdır. Bir kişi birden çok rol üstlenebilir; yüksek riskli işte hazırlayan tek onaylayan olamaz. Yapay zekâ ajanı kapı onaylayamaz.

04  /  UX-001

# Ürün ve görev analizi

G0–G2 | Yeni ürünlerde doğrulanmış gereksinimler; mevcut ürünlerde kod, sözleşmeler, gerçek davranış ve iş kuralları birlikte incelenir. Kaynak kod tek başına doğru iş akışını garanti etmez.

| Kural | Zorunlu analiz ve kanıt |
| --- | --- |
| PF-02 · Kaynak kaydı | Kaynak türü, konumu (dosya/satır, doküman bölümü veya gözlem), sürüm/tarih, kapsam ve güven düzeyi. Erişilemeyen kaynaklar açıkça yazılır. |
| PF-03 · Görev envanteri | Her görev: ID, rol, tetikleyici, amaç, önkoşul, girdi, beklenen gerçek sonuç, sonkoşul ve başarı ölçütü. Ölçüt yalnız ekranın açılması değildir. |
| PF-04 · Mevcut davranış | AS-IS akışta kullanıcı eylemleri, otomatik işler, servis/cihaz bağımlılıkları, izinler, kayıt ve yan etkiler; alternatif yollar ve mevcut kusurlar gösterilir. |
| PF-05 · Hedef davranış | TO-BE akışta her adımın amacı, beklenen çıktı ve AS-IS farkı belirtilir. Mevcut işlev, düzeltme önerisi ve yeni işlev ayrı etiketlenir. |
| PF-06 · Çelişki ve varsayım | Kod, gereksinim ve gerçek davranış farklıysa farkı kaydet; iş kuralı yetkilisi veya geçerli testle çöz. Kritik belirsizlikte tahmini gerçek gibi kullanma. |
| PF-07 · En az sürtünme | Mevcut ve hedef akışı zorunlu kullanıcı eylemi, tekrar giriş, bekleme, hata/geri dönüş ve görev süresi açısından karşılaştır. Güvenlik, izin ve bilinçli karar korunur. |

# G2 kabul ölçütü

Normal ve alternatif akışlar, izin/yetki reddi, boş veri, hata, kesinti, iptal, tekrar ve dönüş yolları kapsanır. Onaylı hedef kaynakları ve iş kurallarıyla eşleşir. Çözülemeyen kritik farklar sonraki aşamayı engeller.

05  /  UX-001

# Durum ve geçiş sözleşmesi

G2–G3 | Ekran sırası bir iş akışı değildir. İşlem durumu, ekran durumu ve gerçek veri sonucu ayrı modellenir. Her geçişe benzersiz ID atanır.

| Kural | Zorunlu davranış |
| --- | --- |
| PF-08 · Geçiş kaydı | Geçiş ID; kaynak durum; tetikleyici (kullanıcı/sistem); önkoşul; doğrulama; hedef durum; yan etki; hata/iptal/tekrar yolu; kaynak ve test ID. |
| PF-09 · Otomatik geçiş | Sistem sonucu doğrulandıysa gerekli sonraki aşamaya otomatik ilerler. Kullanıcıdan yalnız anlamlı seçim, izin, onay veya düzeltme istenir. Zamanlayıcı gerçek başarı kanıtı değildir. |
| PF-10 · Başarı koşulu | Başarı yalnız güvenilir işlem sonucu ve gerekli sonkoşullar doğrulanınca gösterilir. Menü, doğrudan URL, geri düğmesi veya test aracıyla atlanamaz. |
| PF-11 · İptal / geri dönüş | İptal isteği ile iptal sonucu ayrılır. Vazgeçilen iptal geçerli işlemi bozmaz. İptal sonrası geç gelen yanıt yeni oturumu değiştiremez; geri dönüş bağlamı korunur. |
| PF-12 · Hata ve yeniden deneme | Hata kaynağı, kurtarılabilirlik ve tekrar başlangıcı tanımlı. İzin reddi geldiği göreve döner. Başarılı önceki iş gereksiz tekrarlanmaz; güvenlik veya geçerlilik gerektiriyorsa yeniden yapılır. |
| PF-13 · Zaman ve yarış | Zaman aşımı, art arda tıklama, geç/çift yanıt, uygulama arka plana geçişi, bağlantı kopması ve eşzamanlı değişiklik için deterministik geçiş ve temizleme kuralları. |
| PF-14 · Durum tutarlılığı | Ulaşılamayan durum, çıkışsız döngü, çelişkili bayrak, eski veriyle yeni başarı ve yetkisiz atlama bulunmaz. Her bitiş durumu güvenli kapanış veya devam yolu içerir. |

# Örnek (genel)

T-01: Bekliyor → işlem talebi → önkoşullar geçerli → İşleniyor. T-02: İşleniyor → doğrulanmış başarılı yanıt → Tamamlandı. T-03: İşleniyor → geçerli hata → Kurtarma. T-04: İşleniyor → onaylı iptal → İptal edildi. Her geçiş bağımsız test edilir.

06  /  UX-001

# Etkileşim ve prototip

G3–G5 | Görsel tasarım yalnız doğrulanmış akışa hizmet eder. Kullanıcının hedefi ile uygulamanın teknik iç adımları aynı şey değildir.

| Kural | Zorunlu uygulama |
| --- | --- |
| PF-15 · Ekran gerekçesi | Ekran ID; bağlı görev/geçiş; kullanıcı ihtiyacı; giriş/çıkış koşulları; gerekli bilgi; ana/ikincil eylem; platform ve durumlar. Gerekçesiz ekran yok. |
| PF-16 · Eylem sözleşmesi | Her görünür eylem gerçek ve test edilebilir davranışa bağlıdır. Ne zaman kullanılabilir, hangi veriyi etkiler, geri bildirim ve odak sonucu nedir tanımlanır. |
| PF-17 · Sadeleştirme | Teknik alt aşama için ayrı sayfa veya onay gerekmez. Anlamlı bekleme ve ilerleme gösterilir. Gereksiz seçim, devam düğmesi, tekrar veri girişi, modal ve gezinme kaldırılır. |
| PF-18 · Kullanıcı kontrolü | Otomasyonun sonucu görünür; gerektiğinde durdurma, geri alma ve düzeltme sunulur. Erişilebilir alternatifler ve gerçek izin akışları korunur. |
| PF-19 · Prototip ayrımı | Canlı sistem, mock ve öneri ayrılır. Örnek veriler etiketlenir; gerçek kamera/cihaz/servis, doğrulama veya kayıt yapılmış gibi sunulmaz. |
| PF-20 · Test aracı ayrımı | Simülasyon senaryosu ve hata tetikleyicileri kullanıcı arayüzü dışında yer alır. Test aracı da gerçek geçiş koşullarını izler; sonuca doğrudan atlama kullanıcı akışı değildir. |
| PF-21 · Bütün akış | Normal, boş, yükleniyor, başarısız, iptal ve kurtarma durumları tıklanabilir veya açıkça kapsam dışı. Görsel örnek, akış prototipi ve gerçek uygulama ayrı teslim türleridir. |

# G5 kabul ölçütü

Her görünür kontrolün amacı ve geçişi doğrulanır. Başarı, hata, iptal, tekrar ve geri davranışları beklenen sonuçla eşleşir. Prototip testleri cihaz veya üretim uygunluğu kanıtı sayılmaz.

07  /  UX-001

# Kanıt ve bağımsız denetim

G6 | Tasarlanan sistem kendi doğruluğunun tek kaynağı olamaz. Beklenen sonuçlar kaynak gereksinim, iş kuralı veya onaylı hedef sözleşmesinden türetilir.

| Kural | Kanıt / kabul koşulu |
| --- | --- |
| PF-22 · İzlenebilirlik | Kaynak → görev → iş kuralı → durum/geçiş → ekran/eylem → test → kanıt. Her bağlantı iki yönlü izlenebilir; karşılıksız gereksinim, ekran ve eylem denetlenir. |
| PF-23 · Negatif test | Önkoşul eksikliği, doğrudan sonuca erişim, geç/çift olay, iptal, geri, tekrar ve kesinti test edilir. Beklenen veri ve yan etkiler dahil; yalnız tıklanabilirlik başarı değildir. |
| PF-24 · Bağımsız bakış | Ürün/iş kuralı, durum-geçiş, kullanılabilirlik, erişilebilirlik ve teknik güvenilirlik ayrı denetlenir. Mümkünse farklı denetçi/ajan. Tek ajan ise ayrı denetim geçişi yapılır ve bağımsızlık sınırı belirtilir. |
| PF-25 · Kanıt niteliği | Test ID, kaynak sürümü, ortam, veri, beklenen, gerçekleşen, sonuç ve kanıt dosyası. Çalıştırılmayan test geçmez; sahte ekran veya rapor kanıt değildir. |
| PF-26 · Teslim engeli | Doğrulanmamış akış, yanlış sonkoşul, atlanabilir önkoşul, veri kaybı, güvenlik veya erişilebilir temel görev kusuru engeldir. Eksik kanıt = doğrulama bekliyor. |
| PF-27 · Değişiklik etkisi | Değişen kural veya geçişin bağlı ekran, platform ve testleri yeniden doğrulanır. Denetçi bulgusu kapatılmadan ilgili kapı geçmez. |

# Zorunlu teslim kaydı

Kaynak envanteri; AS-IS/TO-BE ve fark listesi; görev/ekran/eylem envanteri; geçiş matrisi; test/kanıt matrisi; açık bulgular ve G0–G6 kararları. Prototip onayı ile üretim onayı ayrı kaydedilir. Kanıt yetersizse “taslak / doğrulama bekliyor” etiketiyle teslim edilebilir, tamamlanmış sayılmaz.

08  /  UX-001

# Görsel sistem ve tokenlar

Aşağıdaki renk ve ölçüler başlangıç profili önerileridir; marka zorunluluğu değildir.

| Semantik token | Örnek değer / kullanım |
| --- | --- |
| color.primary / text | #0054C7 / #14213D — birincil eylem ve ana metin |
| color.surface / canvas | #FFFFFF / #F5F7FA — içerik ve arka plan |
| color.muted / border | #475569 / #64748B — yardımcı metin ve gerekli sınır |
| color.selected / focus | #E3EEFF / #0054C7 — seçim zemini ve odak (ortama göre test) |
| color.success / danger / warning | #16733B / #B42318 / #8A4B08 — metin, ikon ve durum anlamı |
| color.on-primary | Açık #FFFFFF / koyu #0B1730 — birincil zemin üzerindeki metin |
| koyu · primary / text | #8AB4FF / #EEF2F8 |
| koyu · surface / canvas | #161D2B / #0C111C |
| koyu · muted / border | #B4C0D1 / #8494AA |
| koyu · selected / focus | #1D3157 / #8AB4FF |
| koyu · success / danger / warning | #6FD495 / #FF9C92 / #F0B86E |
| space / radius | 4, 8, 12, 16, 24, 32, 48; köşe 6–8 (platform birimi) |
| type / size | Sistem sans-serif; web 16 gövde, 14 yardımcı, 20–24 bölüm, 28–32 başlık CSS px eşdeğeri. |
| density / motion | Rahat ve yoğun profil; azaltılmış hareket seçeneği; hareket ve süre merkezi token. |

# Görsel disiplin

| Kural | Zorunlu uygulama / kabul koşulu |
| --- | --- |
| VIS-01 · Merkezi tema | Renk, ölçü, yazı, ikon, gölge ve hareket merkezi semantik kaynaklardan gelir. Ekran düzeyinde rastgele sabit değerler ve kopya stiller kullanılmaz. |
| VIS-02 · Hiyerarşi | Birincil görev ilk bakışta anlaşılır. İç içe kartlar, tekrarlı başlıklar, gereksiz çizgiler ve dekor azaltılır. |
| VIS-03 · Okunabilirlik | Metin büyütülebilir; satır yüksekliği, uzun etiket, dar alan, koyu tema ve yüksek kontrast profili test edilir. |
| VIS-04 · Sayılar | Karşılaştırılabilir sayılar sağa hizalanır; mümkünse tabular rakamlar. Kimlik kodları gerektiğinde eş aralıklı yazıyla ayrıştırılır. |
| VIS-05 · Durum | Bilgi yalnız renge dayanmaz; metin/ikon/işaret ve programatik durum birlikte kullanılır. Kontrast gerçek komşu renkler üzerinden ölçülür. |

Referans seçim ekranı: uygulama kabuğu → görev başlığı ve bağlam → gerekiyorsa adım göstergesi → arama/filtre → seçim listesi → seçim özeti → ikincil ve birincil eylem. Bu sıra ekran tipine ve platforma göre uyarlanır.

09  /  UX-001

# Navigasyon ve bileşenler

Ekranlar görev temelli tasarlanır; ortak bileşenler tek bir davranış sözleşmesine uyar.

| Kural | Zorunlu uygulama / kabul koşulu |
| --- | --- |
| UI-01 · Kabuk | Aktif konum, hesap/çalışma bağlamı, yetkiye uygun menü ve güvenli çıkış anlaşılır. Bağlantı ve bekleyen iş sayısı yalnız doğrulanmış durumdan gösterilir. |
| UI-02 · Başlık ve gezinme | Tek görev başlığı; açıklama gerektiğinde. Breadcrumb yalnız gerçek hiyerarşide; geri hareketi, filtreyi ve seçili sekmeyi güvenli biçimde korur. |
| UI-03 · İş kuyruğu | Özet, iş listesi ve detay birbirine tutarlı bağlanır. Uyarıya tıklama ilgili filtre, kayıt ve nedeni açar; erişim yetkisi yeniden doğrulanır. |
| UI-04 · Arama / seçici | Etiketli, gerektiğinde bütünleşik aranabilir seçici; klavye desteği, temizleme, eşleşme adedi ve boş sonuç mesajı. Arama, görünmez seçimi silmez; saklı seçim açıkça belirtilir. |
| UI-05 · Tablo / liste | Başlık ve sıralama semantiği; sabit kimlik sütunu gerektiğinde; sayfalama/sanal liste erişilebilir. Tekli seçim radio, çoklu seçim checkbox veya eşdeğer yerel kontrol. |
| UI-06 · Adım / özet | Geçerli adım, tamamlanan adımlar ve geri dönüş koşulları görünür. Seçim özeti ve bir sonraki eylem anında güncellenir. |
| UI-07 · Eylemler | İşlem grubunda tek baskın birincil eylem; ikincil eylem açık. Platformun yerel sırası izlenir. İkon eyleminin erişilebilir adı, gerekirse açıklama ipucu vardır. |
| UI-08 · Pasif öğe | Kullanılamama nedeni ve mümkünse açma yolu görünür veya erişilebilir açıklanır. Sadece hover ipucuna güvenilmez; gizli işlevler kullanıcıyı yanıltmaz. |
| UI-09 · Diyalog | Anlamlı ve güvenli başlangıç odağı, modal içinde kontrollü gezinme, kapanışta önceki anlamlı odağa dönüş. Esc/geri güvenli kapanış sağlar; Enter yalnız uygun eylemde çalışır. |
| UI-10 · Yardım / hız | Bağlamsal yardım, anlamlı kısayollar ve gerekiyorsa komut araması. Kısayollar keşfedilebilir; platform ve yardımcı teknoloji komutlarıyla çakışmaz. |

10  /  UX-001

# Formlar ve işlem bütünlüğü

Kullanıcı hatası, bağlantı kopması veya eşzamanlı değişiklik veri kaybına ve yanlış işlem sonucuna dönüşmemelidir.

| Kural | Zorunlu uygulama / kabul koşulu |
| --- | --- |
| FLOW-01 · Girdiler | Kalıcı alan etiketi, biçim/örnek ve gerektiğinde yer tutucu. Zorunluluk gerçek doğrulamayla tutarlı; yanlış önseçim yok. İlgisiz alanlar bağlamsal gizlenir, veri etkisi açıklanır. |
| FLOW-02 · Doğrulama | Alan altı açıklama, hata özeti gerektiğinde ve ilk anlamlı hataya odak. Girilmiş veri korunur. İstemci yardım eder; sunucu yetki ve iş kurallarını kesin doğrular. |
| FLOW-03 · Kirli form | Alt kayıtlar dahil değişiklik izlenir. Yenileme, gezinme, kapanma ve hesap değişiminde kaydet / vazgeç / devam seçenekleri; güvenli taslak mümkünse saklanır. Hassas veri taslakta tutulmaz. |
| FLOW-04 · Kritik işlem | Silme, geri alınamaz veya finansal/hukuki sonuçlu işlemde kapsam ve sonuç gösterilir; uygun olduğunda önizleme, düzeltme, onay veya geri alma sağlanır. |
| FLOW-05 · Tekil işlem | Gönderim sırasında tekrar tetikleme önlenir; istemci/sunucu tekrarlarına karşı idempotency veya eşdeğer tekilleştirme kullanılır. Belirsiz sonuçta durum sorgulanır. |
| FLOW-06 · Toplu işlem | Seçili kapsam, toplam adet ve etki açık. Tüm sayfalar mı mevcut sayfa mı belirtilir. Kısmi başarıda başarılı/başarısız öğeler ayrılır; yalnız uygun olanlar yeniden denenir. |
| FLOW-07 · Eşzamanlılık | Sürüm çakışmasında sessiz üzerine yazma yapılmaz. Güncel kayıt ve kullanıcının değişiklikleri gösterilir; birleştirme veya tekrar yükleme güvenli seçenektir. |
| FLOW-08 · Seri iş | Başarı geri bildirimi akışı gereksiz modal ile kesmez. Sıradaki kayda geçiş yalnız seri çalışma modunda, kullanıcının beklentisi ve seçim bağlamı korunarak yapılır. |
| FLOW-09 · İş kısıtları | Kilitli, yetkisiz veya süresi geçmiş kayıtlar için neden ve mümkün sonraki adım açıklanır. İş kuralı ihlali yalnız arayüz kontrolüne bırakılmaz. |

11  /  UX-001

# Durum matrisi ve dayanıklılık

Her bileşen ve ekran için uygulanabilir durumlar tasarlanır. Uygulanmayan durumlar gerekçelendirilir.

| Durum | Beklenen davranış |
| --- | --- |
| Varsayılan / hover / pressed | Net başlangıç, etkileşim işareti ve basma geri bildirimi; hover dokunmatik için zorunlu değildir. |
| Focus / selected | Görünür odak; seçim işareti ve programatik değer. Odak ile seçim aynı şey değildir. |
| Disabled / read-only | Neden ve izin verilen eylemler açık. Salt okunur içerik gerektiğinde seçilebilir. |
| Loading / progress | Tekrar gönderim önlenir; uzun işlemde aşama, mümkünse ilerleme ve güvenli iptal. |
| Empty / no results | Henüz veri yok ve filtre sonucu yok ayrı açıklanır; bağlamsal sonraki adım. |
| Error / success | Veri korunur; çözüm ve tekrar deneme yolu, anlaşılır başarı bilgisi. |
| Offline / stale | Bağlantı kaybı ve son güncelleme zamanı görünür; eski veri güncel gibi sunulmaz. |
| Partial / conflict | Kısmi sonuç veya çakışma ayrı belirtilir; kurtarma ve kapsam görünür. |
| Unauthorized / expired | Güvenli yeniden kimlik doğrulama veya erişim yolu; hassas içerik sızmaz. |

# RES · Performans ve hata kurtarma

RES-01 — Önerilen başlangıç bütçesi: yerel etkileşim geri bildirimi yaklaşık 100 ms içinde; 1 saniyeyi aşan beklemede görünür durum, 10 saniyeyi aşan işlemlerde ilerleme/iş durumu ve mümkünse iptal. Bunlar harici standart şartı değil, ürünün ölçümle uyarlayacağı hedeflerdir.

RES-02 — Arka plan yenilemesi, düzenlenen alanı veya odağı bozmaz. Ağ zaman aşımı, hatalı yanıt, tekrar bağlanma ve uygulamanın kapanıp açılması test edilir. Çevrimdışı yazma destekleniyorsa kuyruk, senkron durumu ve çakışma politikası görünür; desteklenmiyorsa işlem engellenir ve taslak güvenli korunur.

RES-03 — Hata mesajı sorunu ve eylemi açıklar; istisna ayrıntıları veya hassas veri kullanıcıya sunulmaz. Destek için gerektiğinde kişisel veri içermeyen takip kodu sağlanır.

12  /  UX-001

# Platform profilleri

Piksel, CSS px, pt ve dp birbirine eşit varsayılmaz. Ortak işlevler platforma uygun biçimde sunulur.

| Platform | Uygulanacak profil ve test |
| --- | --- |
| Web | 320 CSS px eşdeğer genişlikte yeniden akış; %200 metin büyütme, klavye ve tarayıcı geri hareketi; semantik HTML veya eşdeğeri. Dokunma hedefi önerisi 44×44 CSS px; AA için 2.5.8 ayrıca doğrulanır. |
| Masaüstü | Doğal menü, kısayol, pencere ve odak davranışı. Yoğun kontrol/satır için 36 mantıksal birim başlangıç önerisi; daha büyük profil seçilebilir. Minimum pencereyi mantıksal çalışma alanına göre belirle; 100/125/150/200% DPI ve gerçek kullanılabilir yükseklikle test et. |
| iOS / iPadOS | HIG, yerel geri/sekme/sayfa davranışı, safe area, Dynamic Type, VoiceOver. Dokunma hedefi önerisi 44×44 pt. Telefon ve tablet düzenleri uygun biçimde ayrılır. |
| Android | Material ve Android davranışları; 48×48 dp dokunma hedefi önerisi, sistem geri hareketi, TalkBack, yazı ölçeği, ekran yönü ve pencere boyut sınıfları. |
| Dokunmatik terminal | Kullanım mesafesi ve ortam ışığına göre büyük hedefler, net geri bildirim, alternatif giriş ve kolay başlangıca dönme. Oturum bitiminde kullanıcı verileri korunur/temizlenir; zaman aşımı erişilebilir. |
| PDF / Excel | Ekranın piksel kopyası değil, amaca uygun okunabilir belge. Sayfa, tablo, başlık, sayı ve erişilebilirlik semantiği; uç veriyle çıktı doğrulaması. |

# PLAT-01 · Uyarlanabilir düzen

Gezinme ve içerik genişliğe göre yeniden düzenlenir; zorunlu bilgi ve işlemler kaybolmaz. Dar ekranda tablo listeye dönüşebilir; iki boyutlu veri için gerekçeli yatay kaydırma sağlanabilir. Sabit eylemler odağı, klavyeyi veya içeriği örtmez.

# PLAT-02 · Proje profili zorunluluğu

Desteklenen işletim sistemi/tarayıcı, en küçük kullanılabilir pencere, gerçek cihazlar, erişilebilirlik araçları, yoğunluk, performans bütçesi ve test verisi ürün profilinde açıkça kayıt altına alınır. Fiziksel ekran çözünürlüğü ile ölçeklenmiş mantıksal alan ayrı hesaplanır.

13  /  UX-001

# Erişilebilirlik sözleşmesi

Web için WCAG 2.2 A + AA tam kapsam; diğer yüzeylerde WCAG2ICT ve yerel erişilebilirlik gereksinimleriyle uyarlama.

| Kriter kümesi | Ölçülebilir kabul |
| --- | --- |
| A11Y-01 · Algılanabilirlik | 1.1.1 metin alternatifi; 1.3.1 ilişkiler; 1.4.1 renk dışında bilgi. 1.4.3 normal metin 4,5:1, büyük metin 3:1; 1.4.11 gerekli kontrol/grafik bilgisi 3:1 (istisnalar saklı). |
| A11Y-02 · Ölçek ve düzen | 1.4.4 %200 metin büyütme; 1.4.10 320 CSS px eşdeğerinde yeniden akış (iki boyutlu içerik istisnası); 1.4.12 metin aralığı değişikliklerinde kayıp yok. |
| A11Y-03 · Klavye ve odak | 2.1.1 klavye; 2.1.2 tuzak yok; 2.4.3 mantıklı odak; 2.4.7 görünür; 2.4.11 odak tamamen örtülmez. Modal ve tooltip davranışları test edilir. |
| A11Y-04 · Hedef ve hareket | 2.5.8 en az 24×24 CSS px veya kriterdeki istisna; 2.5.7 sürüklemenin tek işaretçi alternatifi (istisnalar dahil). 2.5.3 görünür etiket erişilebilir adda bulunur. |
| A11Y-05 · Form / kimlik | 3.3.1 hata tanımlama; 3.3.2 etiket; 3.3.3 öneri; 3.3.4 ilgili kritik işlemlerde hata önleme; 3.3.7 tekrarlı giriş azaltma; 3.3.8 erişilebilir kimlik doğrulama. Şifre yöneticisi ve yapıştırma engellenmez. |
| A11Y-06 · Semantik | 4.1.2 ad, rol, değer; 4.1.3 durum mesajları. Ekran okuyucu ile dinamik değişimler, okuma sırası ve seçici durumları doğrulanır. |
| A11Y-07 · Diğer kriterler | Medya altyazı/sesli betimleme, zaman sınırı, yanıp sönme, dil, tutarlı yardım, gezinme ve tüm diğer uygulanabilir A/AA kriterleri resmi kontrol listesiyle tek tek değerlendirilir. |

Bu tablo özet olup WCAG’nin tam kriter listesinin yerine geçmez. Web uygunluğu iddiası için tüm sayfalar ve uçtan uca işlemler, kullanılan teknolojiler ve varsa kapsam sınırları belgelenir. Otomasyon tek başına yeterli değildir.

Test araçları: web ve masaüstünde klavye, ekran okuyucu (ör. NVDA); iOS VoiceOver, Android TalkBack; ayrıca yakınlaştırma, yüksek kontrast, azaltılmış hareket ve gerçek dokunma testleri.

14  /  UX-001

# Veri, dil ve belge çıktıları

Bilginin doğru yorumlanması, korunması ve gerektiğinde başka bir sisteme taşınması tasarımın parçasıdır.

| Kural | Zorunlu uygulama / kabul koşulu |
| --- | --- |
| DATA-01 · Dil | Kısa, kullanıcı terminolojisine uygun eylem ve hata metni. Teknik kod yerine sorun + çözüm. Dil değişimi, uzun çeviri, çoğul ve sağdan sola düzen gerektiğinde test edilir. |
| DATA-02 · Biçim | Yerel tarih, saat dilimi, para birimi, ondalık ve sayı biçimi; belirsiz tarih/saat yok. Hesap hassasiyeti ve yuvarlama iş kurallarına uygun; birim görünür. |
| DATA-03 · Kimlik | Gerektiğinde kimlik ve değerler kopyalanabilir. Hassas bilgi varsayılan maskeli; yetkili erişim ve kopyalama politikası geçerli. Log ve hata metninde sırlar bulunmaz. |
| DATA-04 · Grafik / harita | Başlık, birim, zaman aralığı, kaynak/güncellik ve filtre bağlamı. Grafik yalnız renkle anlatılmaz; erişilebilir özet veya veri tablosu sağlanır. Harita için metinsel alternatif ve seçim listesi. |
| DATA-05 · Güvenlik UX | İzin reddi, oturum süresi ve yeniden kimlik doğrulama anlaşılır. Yetki sunucuda kontrol edilir; istemci gizlemesi güvenlik değildir. Oturum ve cihaz değişiminde uygun veri temizliği. |
| DOC-01 · PDF | Seçilebilir metin, mantıklı okuma sırası, başlık ve tablo yapısı, sayfa numarası, dil ve gerektiğinde etiketli PDF / alternatif metin. Uzun unvan, çok satır, büyük tutar, sayfa sonu ve boş veri render edilir. |
| DOC-02 · Excel | Başlık satırları, gerçek sayısal/tarih hücreleri, birim ve filtre bağlamı; anlamlı sayfa adları, gereksiz birleşik hücre yok. Büyük veri ve yerel biçimler; formül doğruluğu ve dışa aktarma güvenliği. |
| DOC-03 · Tutarlılık | Ekran, PDF, Excel ve yazdırma aynı yetkili veri, filtre ve hesap kurallarına dayanır. Çıktı tarihi, kapsam ve toplamlar kontrol edilir; hassas bilgi dışa aktarımı sınırlandırılır. |

Belge erişilebilirliği için görsel render yeterli değildir: etiket/okuma sırası ve tablo semantiği ayrıca denetlenir. PDF/UA hedefi gerekiyorsa ürün profiline eklenir; ayrı doğrulama yapılır.

14  /  UX-001

# Kişisel ve biyometrik veri

Kişisel veri işleyen her akışta zorunludur. Hukuki dayanak ilgili mevzuata göre yetkili kişi tarafından doğrulanır; bu bölüm hukuki görüş yerine geçmez.

| Kural | Zorunlu uygulama / kabul koşulu |
| --- | --- |
| PRIV-01 · Aydınlatma | Toplamadan önce hangi veri, amaç, saklama süresi, veri sorumlusu ve paylaşım açıklanır. Hukuki dayanak ürün profilinde kayıtlıdır. |
| PRIV-02 · Açık rıza | Dayanak rıza ise ayrı, önceden işaretlenmemiş ve geri alınabilir olur. Reddin sonucu ve varsa başka yol açıklanır. Rıza tek dayanak varsayılmaz. |
| PRIV-03 · Asgari veri | Yalnız görevin gerektirdiği veri okunur, gösterilir ve saklanır. Hassas alanlar maskelenir. |
| PRIV-04 · Biyometri | Yüz, parmak izi ve belge görüntüsü için saklama ve silme süresi, şifreleme ve erişim tanımlanır. Log, analitik ve hata raporuna yazılmaz; testte sentetik veya izinli veri kullanılır. |
| PRIV-05 · Alternatif | Kamera, biyometri veya beden hareketi gerektiren görevde bunu yapamayan ya da istemeyen kullanıcı için erişilebilir başka yol sunulur; yoksa gerekçe ve risk onaylanır. |
| PRIV-06 · Doğruluk iddiası | Yapılmayan kontrol geçti veya doğrulandı diye gösterilmez. Ekrandaki sonuç, gerçekten çalıştırılan kontrollerle sınırlıdır. |

15  /  UX-001

# Yayın öncesi kalite kapısı

Her teslimat için aşağıdaki kontroller gerçek uygulama ve temsilî/uç veriler üzerinde kanıtlanır.

| Kapı | Kanıt / geçiş ölçütü |
| --- | --- |
| QG-01 · İşlev | Temel görev, hatalı giriş, geri dönüş, yetki ve iş kuralları için uçtan uca test; beklenen gerçek sonuçla eşleşme. |
| QG-02 · Veri | Kaydedilmemiş form, çift gönderim, bağlantı kesilmesi, çakışma ve kısmi başarı senaryolarında veri bütünlüğü; sessiz kayıp veya çoğaltma yok. |
| QG-03 · Bileşen | Uygulanabilir durum matrisi, klavye, etiket, seçim, pasiflik nedeni, bağlam koruma ve uyarıdan kayda geçiş testleri. |
| QG-04 · Erişilebilirlik | Tüm uygulanabilir kriterler için otomatik + manuel test; ekran okuyucu ve gerçek cihaz; her kriter geçti/kaldı/uygulanmaz ve kanıtla kaydedilir. |
| QG-05 · Görsel | Desteklenen boyutlar, DPI, açık/koyu tema, uzun metin, büyük sayı, boş/hata/yükleniyor; görsel regresyon ve insan incelemesi. Belge çıktıları sayfa sayfa incelenir. |
| QG-06 · Performans | İşlem başlangıç ve tamamlanma süreleri, gecikme yüzdelikleri, hata ve zaman aşımı; ürün profili bütçelerine uygunluk. |
| QG-07 · Kullanılabilirlik | Temsilî kullanıcılarla temel görev testi; başarı oranı, süre, hata, yardım ihtiyacı ve algılanan kolaylık. Hedefler ve örneklem ürün profilinde önceden tanımlanır. |
| QG-08 · Regresyon | Etkilenen komşu akışlar, platformlar, izinler ve çıktı formatları yeniden test edilir; açık sorun ve değişiklik kaydı teslim edilir. |

# Yayın kararı

Kritik veri kaybı, yanlış sonuç, güvenlik açığı, erişilemeyen temel görev veya uygunluk hedefindeki karşılanmamış zorunlu kriter yayın engelidir. Diğer eksikler de çözülmeden ya da geçerli, süreli istisna onayı olmadan teslim edilmez. Görsel benzerlik test kanıtı değildir.

Kanıt şablonu: Kural/görev/geçiş ID | ekran | platform ve sürüm | kaynak | senaryo/veri | beklenen | gerçekleşen | sonuç | kanıt bağlantısı | sorumlu. G0–G6 kapıları ve bölüm 07’deki bağımsız denetim kaydı zorunludur.

16  /  UX-001

# Yönetişim ve geliştirici sözleşmesi

Ürün profili, istisna ve teslimat kayıtları ana standardın uygulanabilirliğini sağlar.

# GOV-01 · Ürün profili

Ürün adı (yalnız ayrı profil), sahip/sorumlu, desteklenen platformlar, tema tokenları, roller/izinler, görevler ve iş kuralları, terminoloji, yerel biçimler, performans ve kullanılabilirlik hedefleri, desteklenen cihaz/yardımcı teknoloji matrisi, belge formatları ve veri güvenliği sınıfları tanımlanır.

# GOV-02 · Değişiklik ve istisna

Ana standart sürümlenir. Yeni bileşen veya davranış ortak katalogda anatomisi, durumları, erişilebilirlik, kullanım örnekleri ve testleriyle tanımlanır. İstisna kaydı: kural ID, kapsam, neden, etki/risk, alternatif, onaylayan, bitiş tarihi ve yeniden değerlendirme. İstisna, harici zorunluluğu geçersiz kılamaz.

# GOV-03 · Geliştirici ve yapay zekâ ajanı talimatı

UX-001 v3.1 ve geçerli ürün profilini zorunlu kabul kriteri olarak kullan. Önce G0–G6 kapılarını kapsamla eşleştir; AS-IS kanıtlarını çıkar, hedef akışı doğrula ve ekran/eylem envanterini oluştur. Değişikliğin risk sınıfını PF-28’e göre belirle. Akış onaylanmadan onaylı görsel tasarım üretme; keşif taslağını PF-01 uyarınca etiketle. Mevcut ortak bileşen ve temayı koru; kullanıcı girdisini ve çalışma bağlamını koru; veri bütünlüğü ve güvenliği sunucu tarafı dahil doğrula; varsayımları ve yeni işlev önerilerini ayır. Değişiklikte etkilenen kapıları yeniden aç.

Kural, görev, geçiş ve test kimliklerini kanıt matrisinde bağla. Beklenen sonuçları tasarımdan bağımsız kaynaktan belirle; negatif ve yarış koşulu testlerini çalıştır. Render, erişilebilirlik ve kullanılabilirlik denetimlerini yap. Test edilemeyen noktaları ve bağımsız denetim sınırlamalarını raporla. Kanıtsız test geçmez; blokaj varken tamamlandı veya yayına hazır deme.

# Teslim formatı

| Teslim öğesi | İçerik |
| --- | --- |
| 1. Kapsam | Değişen ekranlar, bileşenler, kurallar ve etkilenen platformlar. |
| 2. Kanıt | Test sonuçları, ekran/çıktı görselleri, erişilebilirlik ve performans bulguları. |
| 3. Açık konular | Kalan hatalar, uygulanmayan kriterlerin gerekçesi, istisnalar ve riskler. |
| 4. Karar | Yayına hazır / engelli / doğrulama bekliyor; gerekçe ve sorumlu. |

17  /  UX-001

# Kaynaklar ve sürüm kaydı

Başvuru kaynakları ve yorum sınırları.

1. ISO 9241-110:2020 — Interaction principles

https://www.iso.org/standard/75258.html

2. Nielsen Norman Group — Ten Usability Heuristics

https://www.nngroup.com/articles/ten-usability-heuristics/

3. SAP Design System / Fiori

https://www.sap.com/design-system/

4. Microsoft Fluent 2

https://fluent2.microsoft.design/

5. Apple Human Interface Guidelines

https://developer.apple.com/design/human-interface-guidelines/

6. W3C — WCAG 2.2 ve kriter kontrol listesi

https://www.w3.org/TR/WCAG22/  |  https://www.w3.org/WAI/WCAG22/quickref/

7. Android Developers — Accessibility

https://developer.android.com/guide/topics/ui/accessibility/apps

8. Material Design 3

https://m3.material.io/

9. W3C — WCAG2ICT

https://www.w3.org/TR/wcag2ict-22/

# Sürüm değişikliği

v1.0 → v2.0: genel görsel sistem ve etkileşim çekirdeği korundu; merkezi tema, veri kaybı koruması, iş kuyrukları, eşzamanlılık, bağlantı dayanıklılığı, platform profilleri, belge çıktıları ve kanıta dayalı kalite kapısı genişletildi. Projeye özgü adlar, teknoloji ve marka kararları genelleştirildi.
v2.0 → v3.0: Flow First, aşama kapıları, mevcut/hedef akış ayrımı, ekran ve eylem gerekçesi, durum-geçiş sözleşmesi, bağımsız denetim ve izlenebilir teslim kanıtı eklendi. Önceki kural kimlikleri korundu.

v3.0 → v3.1: risk sınıfı (PF-28), onay sorumluluğu (PF-29), taslak tasarım ile GOV-03 uyumu, koyu tema başlangıç tokenları, kişisel ve biyometrik veri kuralları (PRIV-01–06) ve ek şablonlar eklendi. Önceki kural kimlikleri korundu.

ISO’nun tam lisanslı metni incelenmemiştir; kamuya açık açıklama ve ilkeler esas alınmıştır. Harici kaynakların tam metni ve geçerli sürümleri uygulama denetiminde ayrıca kontrol edilmelidir. Renkler, süre hedefleri ve iç kalite kuralları bu dokümanın tasarım kararlarıdır; üçüncü taraf standardın birebir hükümleri olarak sunulmaz.

18  /  UX-001

# Ek şablonlar

Boş alanlar doldurulur; uygulanmayan alana gerekçe yazılır.

# Ek A · Kısa değişiklik kaydı

| Alan | Kayıt |
| --- | --- |
| Değişiklik ve kapsam |  |
| Risk sınıfı ve gerekçe (PF-28) |  |
| Görev ve başarı ölçütü |  |
| Kaynaklar ve sürüm |  |
| G0 · G1 · G2 sonucu |  |
| G3 · G4 sonucu |  |
| G5 · G6 sonucu |  |
| Açık konular |  |
| Onaylayan, rol, tarih |  |

Kapı sonucu: GEÇTİ, KALDI veya DOĞRULAMA BEKLİYOR.

# Ek B · Geçiş matrisi

| ID | Kaynak durum | Tetikleyici | Önkoşul | Hedef durum | Hata / iptal | Test ID |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | Bekliyor | Kullanıcı: Gönder | Girdi geçerli | İşleniyor | Bekliyor; veri korunur | TS-01 |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

18  /  UX-001

# Ek şablonlar (devam)

# Ek C · Kanıt kaydı

| Alan | Kayıt |
| --- | --- |
| Test ID ve kural / geçiş ID |  |
| Ekran, platform, sürüm |  |
| Kaynak |  |
| Senaryo ve veri |  |
| Beklenen |  |
| Gerçekleşen |  |
| Sonuç ve kanıt bağlantısı |  |
| Sorumlu ve tarih |  |

# Ek D · İstisna kaydı

| Alan | Kayıt |
| --- | --- |
| Kural ID ve kapsam |  |
| Neden, etki ve risk |  |
| Alternatif önlem |  |
| Onaylayan |  |
| Bitiş ve yeniden değerlendirme |  |

# Ek E · Ürün profili iskeleti

| Alan | Kayıt |
| --- | --- |
| Ürün, sahip ve roller (PF-29) |  |
| Platformlar, cihazlar, erişilebilirlik araçları |  |
| Tema tokenları ve bileşen kataloğu |  |
| Görevler ve iş kuralları |  |
| Dil, terminoloji, yerel biçimler |  |
| Performans ve kullanılabilirlik hedefleri |  |
| Veri sınıfları, hukuki dayanak, saklama süresi |  |
