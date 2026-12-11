# Flow First UX

![ThinkPoint Flow First UX](assets/brand/social-preview.svg)

**ThinkPoint tarafından geliştirilen açık Agent Skill.**

`UX-001 v3.1.0` · Skill `3.2.2` · MIT Lisansı · Değerlendirme sürümü

[English README](README.md)

Önce doğru iş akışı, sonra görsel arayüz. Ürün, iş akışı, etkileşim, erişilebilirlik ve kanıta dayalı kabul için platform bağımsız Agent Skill.

## Kurulum

Güncel Skills CLI için Node.js 22.20 veya üzeri gerekir. Önce `node --version` ile kontrol et.

**macOS / Linux:**

```sh
npx skills add msaglamoz/flow-first-ux
```

**Windows PowerShell:**

```powershell
npx.cmd skills add msaglamoz/flow-first-ux
```

Windows'ta tüm projeler için global kurulum:

```powershell
npx.cmd skills add msaglamoz/flow-first-ux -g
```

PowerShell, dijital olarak imzalanmamış `npx.ps1` dosyasını engellerse yukarıdaki `npx.cmd` komutunu kullan. Bu yöntem Windows komut başlatıcısını kullanır; PowerShell güvenlik politikasını değiştirmek gerekmez. Global kurulu skill'leri listelemek için `npx.cmd skills list -g` çalıştır.

Hedef ajanda kurulum ve skill keşfi ayrıca doğrulanmalıdır.

ZIP'i aç; `flow-first-ux` klasörünün tamamını hedef dizine kopyala. Windows'ta `~` kullanıcı dizinidir (`%USERPROFILE%`).

| Platform | Proje | Tüm projeler | Çağırma |
|---|---|---|---|
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` | `/flow-first-ux` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/flow-first-ux` |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `$flow-first-ux` |

Gerekirse yeni oturum aç. Örnek istek: "Flow First UX kullan; mevcut kaynak koddan iş akışını çıkar ve G0–G6 kanıtlarıyla prototipi değerlendir."

Python 3.12+ önerilir; Git gereklidir (Python 3.9 geriye dönük uyumluluk için test edilmektedir). Python ile `python scripts/validate_skill.py` `python scripts/test_validator.py` ve `python scripts/test_pipeline_selftest.py` komutlarını skill dizininde çalıştır. Ayrıntılı kullanım için İngilizce README ve `assets/workbook.md` dosyasına bak. Başlangıç manifesti doğrulanmamış olduğundan başarısız olmalıdır. Doğrulayıcı kanıt dosyalarının varlığını, özetlerini ve beyan edilen durumları kontrol eder; kanıtın doğruluğunu veya gerçek erişilebilirliği garanti etmez.

Bu paket değerlendirme sürümüdür. Gerçek Antigravity, Claude ve Codex karşılaştırmalı testleri henüz yapılmadı. Skill ve özgün dokümantasyonu MIT lisansı ile yayımlanır (depodaki LICENSE dosyasına bakın). Harici standartlar kendi lisans koşullarına tabidir. GitHub Actions, paketin kendi doğrulayıcı testlerini çalıştıracak şekilde yapılandırılmıştır; uzak CI sonuçları [Actions](https://github.com/msaglamoz/flow-first-ux/actions) sayfasından izlenebilir.

## v3.1: gerçek test yürütme ve onay ayrımı

91 kural; risk sınıfı, kişisel/biyometrik veri ve insan onayı. `references/test-execution.md` yürütme sözleşmesi; `assets/test-plan.template.json` plan şablonu. `scripts/test_pipeline.py plan/begin/collect/check` proje araçlarının ayrı olarak ürettiği test raporlarını, kaynak revizyonunu ve kapsamı denetler. `validate_gates.py` ile birlikte çalıştırılır. Gerçek cihaz, ekran okuyucu, insan kullanılabilirlik testi ve insan onayı otomatik olarak uydurulamaz; eksikse engel kalır. Test planı kapsamının ve test kodunun doğruluğu bağımsız denetim gerektirir. Proje testlerini ayrı, yetkili ve izole bir proje iş akışında yürüt; üretim veya gerçek kişisel veri kullanma.

## ThinkPoint hakkında

Flow First UX, ThinkPoint'in yapay zekâ destekli yazılım geliştirme için doğru iş akışı, kanıta dayalı uygulama ve erişilebilir arayüzleri birleştiren açık mühendislik girişimidir. Ürün adı Flow First UX, teknik skill kimliği `flow-first-ux` olarak korunur. [Marka ve atıf ilkeleri](BRAND.md).

## v3.2: güvenilir test ve akış motoru

[Uygulama kılavuzu (İngilizce)](references/hardened-execution.md) · [Platform adaptörleri](references/platform-adapters.md) · [Değişiklik geçmişi](CHANGELOG.md)

Gerçek Git kaynak özeti, gözden geçirilmiş envanter, durum/geçiş modeli ve yapılandırılmış test raporları zorunludur. Kaynak değiştiğinde eski kanıt geçersiz olur. Boş/atlanan/başarısız raporlar, eksik kapsam ve önceki teknik kapı eksikliği engeldir. Başarısız deneme açıkça yeni denemeyle ilişkilendirilir; geçmiş korunur. Önceki manifest yeniden hazırlanmalıdır; kendiliğinden PASS olmaz. UX-001'in normatif sürümü 3.1.0 olarak kalır. Gerçek ajan, cihaz ve kullanıcı deneyimi sonuçları henüz doğrulanmadı.

CI ayrıca gerçek pytest rapor entegrasyonu ve sürümü sabitlenmiş skills CLI keşfini ve proje dizinine kurulumunu sınar. Skill'in gerçek ajan içinde uygulanması ayrı değerlendirmedir.

## Güvenlik güncellemesi 3.2.1

Socket'in eski revizyonda işaretlediği plan kontrollü komut çalıştırma kaldırıldı. Testler yetkili proje araçları veya CI tarafından ayrı yürütülür; skill yalnızca raporları doğrular. Eski `method: command` planları ve kayıtlar yeniden hazırlanmalıdır. `method: report`, üretici ve harici yürütme metadata bilgisi gerekir. [Yeni kanıt sözleşmesi](references/hardened-execution.md). Harici güvenlik denetiminin geçtiği ancak yeni raporla doğrulanabilir.

## Açık bulgu düzeltmesi 3.2.2

Her OPEN bulguda benzersiz kimlik, açıklama ve geçerli `blocking_gate` (G0–G6) zorunludur. Eksik/geçersiz sınıflandırma tüm kabul kontrollerini engeller. Bulgunun bulunduğu değil, ihlal ettiği en erken kapıyı seçin. Kritik güvenlik, emniyet ve veri bütünlüğü bulgularını `severity: critical`, `blocking_gate: G0` ile işaretleyin; yanlışlıkla sonraki kapıya atanmış kritik bulgu da hemen engeldir. Sonraki kapı bulguları görünür kalır; G6 tüm açık bulguları engeller. Kapalı bulgu gerçek revizyona bağlı kanıt gerektirir. Kritik dışı severity alanı eski kayıt uyumu için isteğe bağlıdır; sistem metinden gerçek etkiyi kendiliğinden anlayamaz. Eski bulguları topluca G6 olarak atamayın veya kanıtsız kapatmayın.
