# Flow First UX — UX-001 v3.1.0

Önce doğru iş akışı, sonra görsel arayüz. Ürün, iş akışı, etkileşim, erişilebilirlik ve kanıta dayalı kabul için platform bağımsız Agent Skill.

## Kurulum

ZIP'i aç; `flow-first-ux` klasörünün tamamını hedef dizine kopyala. Windows'ta `~` kullanıcı dizinidir (`%USERPROFILE%`).

| Platform | Proje | Tüm projeler | Çağırma |
|---|---|---|---|
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` | `/flow-first-ux` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/flow-first-ux` |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `$flow-first-ux` |

Gerekirse yeni oturum aç. Örnek istek: "Flow First UX kullan; mevcut kaynak koddan iş akışını çıkar ve G0–G6 kanıtlarıyla prototipi değerlendir."

Python 3.9+ ile `python scripts/validate_skill.py` `python scripts/test_validator.py` ve `python scripts/test_pipeline_selftest.py` komutlarını skill dizininde çalıştır. Ayrıntılı kullanım için İngilizce README ve `assets/workbook.md` dosyasına bak. Başlangıç manifesti doğrulanmamış olduğundan başarısız olmalıdır. Doğrulayıcı kanıt dosyalarının varlığını, özetlerini ve beyan edilen durumları kontrol eder; kanıtın doğruluğunu veya gerçek erişilebilirliği garanti etmez.

Bu paket değerlendirme sürümüdür. Gerçek Antigravity, Claude ve Codex karşılaştırmalı testleri henüz yapılmadı. Skill ve özgün dokümantasyonu MIT lisansı ile yayımlanır (depodaki LICENSE dosyasına bakın). Harici standartlar kendi lisans koşullarına tabidir. GitHub Actions, paketin kendi doğrulayıcı testlerini çalıştıracak şekilde yapılandırılmıştır; uzak CI çalışması henüz doğrulanmadı.

## v3.1: gerçek test yürütme ve onay ayrımı

91 kural; risk sınıfı, kişisel/biyometrik veri ve insan onayı. `references/test-execution.md` yürütme sözleşmesi; `assets/test-plan.template.json` plan şablonu. `scripts/test_pipeline.py plan/run/check` proje testlerini çalıştırır, çıktı özeti ve kapsamı denetler. `validate_gates.py` ile birlikte çalıştırılır. Gerçek cihaz, ekran okuyucu, insan kullanılabilirlik testi ve insan onayı otomatik olarak uydurulamaz; eksikse engel kalır. Test planı kapsamının ve test kodunun doğruluğu bağımsız denetim gerektirir. Yalnızca gözden geçirilmiş ve yetkilendirilmiş test komutlarını çalıştır; üretim veya gerçek kişisel veri üzerinde çalıştırma.
