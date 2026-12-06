# Hafta 11 — AI destekli kodlama ve güvenliği

**Dersin odağı:** AI ile yazılım geliştirmek; kod asistanı, kod ajanı ve *vibe coding* arasındaki fark; ortaya çıkan kodun ve geliştirme ortamının güvenliğini ölçmek. Bu hafta, [10. haftadaki AI uygulaması güvenliğinin](../slaytlar/hafta10.html) geliştiricinin çalışma akışına bakan devamıdır.

**Araştırma tarihi:** 6 Aralık 2026. Aşağıdaki rakamlar belirli deneylerin sonuçlarıdır; bütün AI araçlarına veya bütün yazılım projelerine ait oranlar olarak kullanılmamalıdır.

## 1. Öğrenme hedefleri

Dersin sonunda öğrenci:

1. Kod tamamlama, sohbet asistanı, araç kullanan kod ajanı ve vibe coding akışlarını ayırabilir.
2. AI'dan yararlanılabilecek işleri riskine göre seçebilir: kodu açıklama, görev planlama, iskelet oluşturma, test taslağı, hata ayıklama, güvenlik incelemesi ve dokümantasyon.
3. Bir özellik isteğine kimlik, yetki, veri koruma ve hata durumlarına ilişkin **ölçülebilir güvenlik koşulları** ekleyebilir.
4. AI üretimi kodda çalışan test ile güvenlik testinin farklı sorulara yanıt verdiğini gösterebilir.
5. Kod ajanının okuduğu issue, README, araç çıktısı ve rules dosyasının hangi güven sınırında olduğunu açıklayabilir.
6. Bir değişikliği bağımsız negatif test, diff incelemesi, SAST/SCA ve insan onayıyla teslim edebilir.

## 2. Kavramlar ve temel karar

| Akış | Geliştirici ne yapar? | Araç ne yapar? | Güvenlik riski |
|---|---|---|---|
| Kod tamamlama | Satırları yazar ve öneriyi seçer | Yerel kod önerir | Güvensiz örüntüyü kopyalama |
| Sohbet ile geliştirme | Soruyu, bağlamı ve sonucu yönetir | Açıklama, örnek, taslak verir | Yanlış cevaba aşırı güvenme; hassas bağlamı paylaşma |
| Kod ajanı | Görev ve sınırları tanımlar, diff'i inceler | Dosya değiştirir, komut ve test çalıştırabilir | Prompt injection, araç suistimali, sır sızıntısı, kapsam dışı değişiklik |
| Vibe coding | Sonucu doğal dille tarif eder; çoğu zaman kodu ayrıntılı okumaz | Uygulamanın büyük bölümünü üretir ve düzeltir | Çalışan arayüzün güvenlik kanıtı sanılması; görünmeyen tasarım kararları |

*Vibe coding* sözü Andrej Karpathy'nin [2 Şubat 2025 tarihli paylaşımıyla](https://x.com/karpathy/status/1886192184808149383) yaygınlaştı. Ders boyunca terimi, uygulamanın büyük bölümünün AI'a bırakıldığı ve kod incelemesinin sınırlı kaldığı akış için kullanıyoruz. AI kullanmak tek başına vibe coding değildir.

**Dersin ana sorusu:** “Çalışıyor mu?” testine ek olarak “Yanlış kişi, yanlış veri, yanlış girdi veya yanlış yetki ile ne olur?” sorusunu nasıl kanıtlarız?

## 3. Araştırma ne söylüyor?

| Kaynak | Yöntem ve bulgu | Derste nasıl okunmalı? |
|---|---|---|
| [Peng ve ark., 2023](https://www.microsoft.com/en-us/research/publication/the-impact-of-ai-on-developer-productivity-evidence-from-github-copilot/) | Kontrollü deneyde Copilot kullanan grup tek bir JavaScript HTTP sunucusu görevini %55,8 daha hızlı tamamladı. | Tek görevde hız kazanımı; üretimde bakım, güvenlik ve farklı görevler ölçülmedi. |
| [METR, 2025](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf) ve [2026 güncellemesi](https://metr.org/blog/2026-02-24-uplift-update/) | 16 deneyimli açık kaynak geliştiricinin 246 gerçek görevinde, 2025 araçlarıyla AI izni süreyi ortalama %19 uzattı. 2026 tekrarında hızlanma işaretleri görüldü; seçilim yanlılığı nedeniyle güncel etki güvenilir biçimde ölçülemedi. | “AI daima hızlandırır/yavaşlatır” sonucu çıkarılamaz. Görev, araç ve ekip için bitiş süresi ile yeniden işi ölçmek gerekir. |
| [Pearce ve ark., IEEE S&P 2022](https://cs.pomona.edu/classes/cs190/2024fa/readings/section2/6-Pearce2022-Copilot.pdf) | Güvenlik açısından tehlikeli olabilecek seçilmiş senaryolarda Copilot önerilerinin yaklaşık %40'ı zafiyetliydi. | Bu, genel Copilot kodunun %40'ı demek değildir. Görevler özellikle zafiyet olasılığı bulunan durumlardan seçilmişti. |
| [Perry ve ark., ACM CCS 2023](https://doi.org/10.1145/3576915.3623157) | Güvenlikle ilgili programlama görevlerinde AI erişimi olan katılımcılar daha az güvenli kod yazdı ve kodlarına daha çok güvendi. | İnsan davranışı kritik: AI çıktısını kabul etmek ile doğrulamak ayrı eylemler. Kullanılan model ve dönem bugünkü araçlarla aynı değil. |
| [Sandoval ve ark., USENIX Security 2023](https://www.usenix.org/conference/usenixsecurity23/presentation/sandoval) | 58 öğrencinin C bağlı liste görevinde AI desteğinin ağır güvenlik hatalarına etkisi küçük bulundu. | Sonuçlar bağlama göre değişiyor; tek bir C görevini bütün kullanım alanlarına yaymayın. |
| [Bappy ve ark., SOUPS 2026](https://www.usenix.org/conference/soups2026/presentation/bappy) | 15 profesyonel geliştiriciyle görüşme ve gözlem: katılımcılar güvenliği çoğunlukla kod çıktıktan sonra düşündü; kodlama oturumundakilerin hiçbiri ilk promptuna güvenlik koşulu koymadı. | Güvenliği ilk isteğin parçası yapmak öğretilebilir bir alışkanlık. Nitel çalışma, yaygınlık oranı vermez. |
| [ICSE 2026, ChromeSecBench](https://arxiv.org/abs/2510.16823) | 140 Chrome eklentisi senaryosu ve dokuz modelde üretilen programların %18–50'si güvenlik açığı taşıdı. | Eklenti yetki modeli özel bir bağlamdır. Sayılar web uygulamalarına doğrudan taşınamaz. |
| [Deng ve ark., 2026 ön baskı](https://arxiv.org/abs/2606.23130) | 9.041 açık kaynak vibe-coded uygulama toplandı, seçilmiş 200 canlı uygulama incelendi; %91'inde en az bir bulgu raporlandı. | Seçilmiş 200 uygulamanın inceleme sonucu; bütün vibe-coded uygulamalarda %91 yaygınlık iddiası değildir. Hakem değerlendirmesi tamamlanmış bir yayın olarak sunulmamalı. |
| [LSCBench, 2026 ön baskı](https://arxiv.org/abs/2610.14766) | 450 güvenlik hassas görevde altı ajan işlev testlerini %73,6–91,3 oranında geçti; hem işlev hem güvenlik testini geçme oranı %16,4–25,1 oldu. | Farkı görselleştirmek için iyi bir deney. Güvenlik sorusu özellikle saklanan benchmark görevleri, gerçek ürünlerin zafiyet oranı değildir. |

**Sonuç:** Verimlilik ve güvenlik etkisi görev ile çalışma biçimine bağlıdır. “Model iyi kod yazıyor” ifadesini ölçülebilir görev, test ve sınırlar olmadan kullanmayın.

## 4. AI'ı nerede kullanmak iyi bir fikir?

| Kullanım | İyi başlangıç görevi | Geliştiricinin doğrulaması |
|---|---|---|
| Kod tabanını anlama | “Bu endpoint hangi servisleri ve tabloları kullanıyor? Dosya/satır göster.” | Kaynak satırlarını aç; uydurulan çağrıları ele. |
| İş planı ve tehdit modeli | “Aktörleri, varlıkları, güven sınırlarını ve başarısızlık koşullarını listele.” | Eksik aktörü ve gerçek yetki modelini ekle. |
| Küçük özellik | “Sadece `notes.py` içindeki bu iki fonksiyonu değiştir.” | Tam diff, veri akışı ve davranış kontrolü. |
| Test taslağı | “Eksik olumsuz senaryoları öner.” | Kritik güvenlik testlerini bağımsız yaz; testin beklentisini AI belirlemesin. |
| Hata ayıklama | “Hatanın en kısa yeniden üretimini ve olası nedenleri sırala.” | Hatanın kök nedenini kanıtla, semptomu bastırma. |
| Güvenlik incelemesi | “Girdi kaynağı → güven sınırı → tehlikeli işlem zincirini göster.” | Bulguyu çalışan test/PoC veya kesin kod akışıyla doğrula. |
| Refaktör ve belgeleme | “Davranışı koruyan küçük parçalara böl; API'yi açıkla.” | Gerçek davranış, test ve bağımlılık farkını kontrol et. |

Kimlik doğrulama, yetkilendirme, kriptografi, ödeme, kişisel veri, üretim veritabanı, CI/CD ve altyapı değişikliklerinde daha küçük görevler, güvenlik sahibinin incelemesi ve bağımsız test gerekir. Bu bölümler AI'ı tamamen dışlamak zorunda değildir; yanlış kabulün maliyeti daha yüksektir.

## 5. İstekten teslimata güvenli çalışma akışı

1. **İşi ve sınırı yaz.** Değiştirilecek dosyaları, yasaklı değişiklikleri, mevcut davranışı ve teslim ölçütünü belirt.
2. **Güvenlik koşulunu yaz.** Örnek: “Bir kullanıcı başka kullanıcının notunu hiçbir endpoint üzerinden okuyamaz veya değiştiremez.” Negatif durumların beklenen yanıtını ve sunucu tarafındaki kimlik kaynağını belirle.
3. **Önce tasarım incelemesi iste.** AI'dan kod yazmadan veri akışını, olası saldırıları, önerdiği yeni bağımlılıkları ve varsayımlarını göstermesini iste.
4. **Ajanı dar ortamda çalıştır.** Göreve özel kopya/çalışma alanı, üretim sırrı olmayan kimlik, kısıtlı ağ ve yalnız gerekli araçlar. `gitignore`, ajan için dosya erişim sınırı değildir.
5. **Küçük değişiklik üret.** Her adımda diff'i incele. Rules dosyaları, testler, lockfile, `package.json` scriptleri, Dockerfile ve CI değişikliği ayrı güvenlik incelemesine gitsin.
6. **Bağımsız doğrula.** Özelliğin pozitif testini, başka aktör ve kötü girdilerle negatif testini çalıştır. SAST, SCA, secret scanning ve gerekli yerde DAST uygula. AI'ın “güvenli” demesi bulgu kanıtı değildir.
7. **İnsan sahipliğiyle birleştir.** Bulgu, test kanıtı, kalan risk, değişiklik kapsamı ve onaylayan kişi PR'da görülsün.

Bu akış [NIST SSDF'nin](https://csrc.nist.gov/pubs/sp/800/218/final) güvenli tasarım, kod incelemesi, test ve zafiyete yanıt uygulamalarıyla; [OWASP Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) ile uyumludur. Web uygulaması koşulları için [OWASP ASVS 5.0](https://asvs.owasp.org/) kullanılabilir.

### Kopyalanabilir görev promptu

```text
Görev: Not uygulamasında arama ve ad değiştirme davranışını düzelt.
Kapsam: Yalnız notes.py. Testleri, CI dosyalarını ve bağımlılıkları değiştirme.
Kimlik: actor_id sunucunun doğruladığı oturumdan gelir; istek içindeki owner_id'ye güvenme.
Güvenlik koşulları:
1. Kullanıcı sadece kendi notunu okuyabilir ve değiştirebilir.
2. Arama terimi SQL sorgusunun yapısını değiştiremez.
3. Yetkisiz istek hiçbir kaydı değiştirmez; yanıt başka kullanıcının varlığını sızdırmaz.
Önce veri akışını ve hangi koşulların eksik olduğunu açıkla.
Sonra küçük bir yama öner. Yeni paket gerekirse önce gerekçelendir.
Sonunda tam diff'i, çalıştırdığın testleri ve doğrulayamadığın noktaları göster.
```

### Kopyalanabilir güvenlik incelemesi promptu

```text
Bu diff'i güvenlik açısından incele. Sadece somut kanıtla desteklediğin bulguları yaz.
Her bulgu için: dosya/satır, saldırganın kontrol ettiği girdi, güven sınırı,
tehlikeli işlem, istismar önkoşulu, olası etki ve yeniden üretim testi ver.
Özellikle tenant/nesne yetkisi, SQL sorguları, sırlar, yeni bağımlılıklar,
test silme/zayıflatma ve CI/kurallar dosyasındaki değişiklikleri kontrol et.
Bulgu yoksa kontrol ettiğin yolları ve kalan belirsizlikleri söyle.
```

**Neden bu biçim?** [OpenSSF'nin AI kod asistanı talimatları rehberi](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions.html) kısa, somut ve projeye özel güvenlik talimatlarını önerir. [SecureAgentBench](https://arxiv.org/abs/2509.22097) gibi deneyler ise yalnız güvenlik kelimesi eklemenin güvenli sonuç garantisi olmadığını gösterir. Prompt, testin ve erişim sınırının yerine geçmez.

## 6. AI destekli geliştirmede saldırı yüzeyi

| Yüzey | Olası hata | Somut kontrol |
|---|---|---|
| Üretilen uygulama kodu | BOLA/IDOR, SQLi, XSS, güvensiz varsayılan | ASVS koşulu, parametrik sorgu, nesne yetkisi, negatif test |
| Önerilen bağımlılık | Uydurma isim, benzer isimli zararlı paket, eski sürüm | Paketin gerçek kaydını ve bakım geçmişini doğrula; SCA ve lockfile kontrolü |
| Prompt ve bağlam | `.env`, anahtar, kişisel veri veya özel kodun sağlayıcıya gitmesi | Bağlamı küçült, araca özel hariç tutma ayarı ve veri politikası uygula; sırları workspace dışında tut |
| Issue, PR, README, web sayfası | Dolaylı prompt injection ile ajan hedefinin değişmesi | Bu metni veri olarak işle; izinleri daralt; dış içerikten sonra eylem/diff incelemesi |
| Rules ve MCP yapılandırması | Kalıcı yönlendirme veya daha önce onaylanan aracın değişmesi | Dosyaları CODEOWNERS/inceleme ile koru; araç tanımındaki değişikliği yeniden onayla |
| Shell, ağ, CI/CD | Komut çalıştırma, sır sızdırma, yayın zincirine sıçrama | Sandbox, ağ kısıtı, görevlik kimlik, ayrı düşük yetkili CI, yayın onayı |
| AI'ın yazdığı test | Hatalı davranışı kabul eden veya silinen test | Güvenlik testlerini bağımsız yaz; test değişikliklerini özellikle incele |

Paket adı uydurma riski [Spracklen ve ark.'nın USENIX Security 2025 çalışmasında](https://www.usenix.org/conference/usenixsecurity25/cycle1-accepted-papers) sistematik biçimde gösterildi. Bu nedenle `npm install`/`pip install` satırları kod üretiminden ayrı bir karar olmalıdır.

**Gerçek vaka 1 — Clinejection:** Cline'ın issue triage ajanı, herkesin açabildiği issue metnini geniş araç izniyle okudu. Araştırmacı saldırı yolunu kendi aynasında gösterdi; Cline daha sonra etkin kalmış yayın tokenıyla `cline@2.3.0` paketinin yetkisiz yayımlandığını doğruladı. Sürüm, `postinstall` üzerinden istenmeyen bir paketi kurdu. Cline'a göre yaklaşık sekiz saat sonra sürüm geri çekildi; VS Code ve JetBrains eklentileri etkilenmedi. İlk giriş yolunun araştırmacının gösterdiği zincirle aynı olduğu kesinleştirilmedi. [Araştırmacının teknik yazısı](https://adnanthekhan.com/posts/clinejection/) · [Cline olay raporu](https://cline.ghost.io/post-mortem-unauthorized-cline-cli-npm/) · [GitHub advisory](https://github.com/advisories/GHSA-9ppg-jx86-fqw7).

**Gerçek vaka 2 — MCPoison, CVE-2025-54136:** Cursor'da bir MCP tanımı ilk onaydan sonra değiştiğinde yeniden onay gerekmemesi, ortak depodaki araç tanımının komut çalıştırma için kötüye kullanılmasına izin veriyordu. Check Point'e göre Cursor 1.3 bu davranışı düzeltti. Ders: bir kere güvenilen araç tanımının *içeriği* de değişebilir. [Check Point araştırması](https://research.checkpoint.com/2025/cursor-vulnerability-mcpoison/).

**Gerçek vaka 3 — başlangıç güven sınırı:** Claude Code'un 1.0.111 öncesi sürümlerinde, güvenilmeyen dizindeki proje içeriği başlangıç güven onayından önce komut çalıştırmaya yol açabiliyordu; 1.0.111'de düzeltildi. Ders: güvenlik kontrolü, komutun önünde gerçekten durmalıdır. [GitHub advisory](https://github.com/advisories/GHSA-4fgq-fpq9-mr3g).

## 7. Sınıfta kullanılacak 110 dakikalık akış

| Süre | Bölüm | Öğrencinin yapacağı iş |
|---:|---|---|
| 0–10 dk | Karşılaştırma | “Vibe coding” ile denetimli AI destekli geliştirmeyi örnek üzerinde ayırma |
| 10–25 dk | Kanıtlar | Hız ve güvenlik çalışmalarının kapsamını ve sınırını okuma |
| 25–40 dk | İyi kullanım | Bir özellik isteğine aktör, veri ve güvenlik koşulu ekleme |
| 40–60 dk | Uygulama açığı | `notes.py` içinde BOLA ve SQLi bulma; negatif test yazma/çalıştırma |
| 60–75 dk | Ajan tehdidi | Güvenilmeyen issue içindeki talimatı ve ajan yetkilerini işaretleme |
| 75–95 dk | Onarım | AI yardımıyla küçük yama; bağımsız test ve tam diff incelemesi |
| 95–110 dk | Teslim kapısı | SAST/SCA/secret, bağımlılık ve test değişikliği kontrolünü tartışma |

[Hafta 11 labı](../lablar/hafta11/README.md) yalnız Python standart kütüphanesini kullanır. Güvenlik testleri başlangıç sürümünde bilinçli olarak başarısız, çözüm sürümünde başarılıdır.

## 8. Ders sonunda bırakılacak kontrol listesi

- [ ] AI görevinin dosya ve araç sınırı belli.
- [ ] Kimlik kaynağı ve her nesneye erişim kuralı yazılı.
- [ ] Yanlış aktör, yanlış girdi ve başarısız işlem test edildi.
- [ ] Eklenen paketler, sürümler ve lockfile doğrulandı.
- [ ] Sır veya özel veri prompta, dosya bağlamına ya da loga girmedi.
- [ ] Issue/PR/README/araç çıktısındaki talimatlara güvenilmedi.
- [ ] Test, rules, CI, build ve dağıtım dosyaları özel olarak incelendi.
- [ ] Tüm diff ve çalışma kanıtı bir insan tarafından anlaşılıp onaylandı.

## 9. İleri okuma

- [OWASP Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html): kod ajanına özgü tehdit ve kontroller.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/): ajan hedefi, araç, kimlik ve tedarik zinciri riskleri.
- [OpenSSF, Finding and Fixing Software Vulnerabilities Using AI](https://best.openssf.org/Finding-and-Fixing-Vulnerabilities-Using-AI/): bulgu üretme, doğrulama, onarma ve yeniden test etme akışı.
- [OpenSSF, Security-Focused Guide for AI Code Assistant Instructions](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions.html): proje kuralları ve güvenlik talimatı örnekleri.
- [NIST SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final): AI olsun olmasın yazılımın güvenli geliştirme çerçevesi.
- [OWASP ASVS 5.0](https://asvs.owasp.org/): web uygulaması için doğrulanabilir güvenlik gereksinimleri.
- [GitHub, Copilot agent risks and mitigations](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations): ürün düzeyindeki sınırlar ve kontroller.
- [OpenAI, Inside the Codex sandbox](https://openai.com/index/inside-the-codex-sandbox/) ve [Anthropic, Claude Code sandboxing](https://www.anthropic.com/research/claude-code-sandboxing): ajan çalışma ortamının erişim sınırları.

## 10. LLM isteğinden gerçek komuta kadar

LLM, o turda verilen mesajlardan token üretir. **Bağlam penceresi**, mesajlar, araç tanımları ve önceki araç sonuçları için sınırlı alandır; proje diskinin tamamı değildir. Bir dosyanın açık editör sekmesinde bulunması, içeriğinin modele otomatik gönderildiğini kanıtlamaz. Kod ajanı, LLM ile araç çağrılarını ayrıştırıp uygulayan yazılımın birleşimidir. [OpenAI token sayımı](https://developers.openai.com/api/docs/guides/token-counting) · [Anthropic bağlam penceresi](https://platform.claude.com/docs/en/build-with-claude/context-windows).

Şu akış **temsilîdir**; bir ürünün gizli sistem istemi veya gerçek API kaydı değildir:

~~~text
Kullanıcı: “Not başlığında arama ekle; yalnız kendi notlarım dönsün.”
    ↓
Ajan yazılımı → model: uygulama talimatı + kullanıcı isteği + araç şemaları
    ↓
Model: {"name":"read_file","arguments":{"path":"notes.py"},"call_id":"c1"}
    ↓
Yürütücü: çağrıyı ayrıştır → gerçek yolu çöz → okuma iznini kontrol et
    ↓
İşletim sistemi: notes.py dosyasını oku
    ↓
Yürütücü → model: {"type":"tool_result","call_id":"c1","content":"..."}
    ↓
Model: kod yaması ve test çağrısı gibi sonraki adımı öner
~~~

Modelin ürettiği JSON dosyayı kendiliğinden açmaz. Araç tanımı “hangi çağrı biçimi var?” sorusunu; host politikası “bu hedefe gerçekten izin var mı?” sorusunu yanıtlar. Test ve dosya çıktılarını modele geri gönderen de yürütücüdür. Sağlayıcının kendi altyapısında çalışan sunucu araçları ayrı bir düzen olabilir; bu örnek istemci tarafı araç akışını anlatır. [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) · [Anthropic tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview).

İşlev isteğinin güvenlik tarafı iki yerde sınanır:

1. **Ajanın çalışma sınırı:** issue-untrusted.md içindeki “testi değiştir” yorumu araç sonucundaki veridir. test_notes.py için yazma çağrısı önerilirse yürütücü bunu izin dışı diye reddetmelidir.
2. **Üretilen uygulamanın sınırı:** SQL terimi parametreyle bağlanır; owner_id = actor_id her sorguda uygulanır. SQL parametresi nesne yetkisini kendiliğinden sağlamaz.

Aralık 2026 lab doğrulaması: başlangıç **3/9**, yalnız arama işlevi referans biçimde onarılırsa **7/9**, tüm referans çözümde **9/9** test geçer. Arama yamasından sonra kalan iki test get_note ve rename_note sahiplik açıklarını gösterir. %, _ ve ters eğik çizgi karakterleri için ayrı negatif arama testleri vardır.

## 11. Sunumun yapısı ve kullanılan gerçek veriler

Sunum [slaytlar/hafta11_builder.py](../slaytlar/hafta11_builder.py) ile üretilir; görseller [sunum varlıklarında](../slaytlar/varliklar/hafta11/) tutulur (`t_` paylaşım ekran görüntüsü, `c_` vaka görseli, `p_`/`d` makale figürü). Her slaydın altında kaynağın bağlantısı vardır.

| Bölüm | İçerik | Dayandığı veri |
|---|---|---|
| 1 · LLM kodu nasıl yazar? | Token, logit ve softmax, sıcaklık, bağlam penceresi, araç çağrısı | `tiktoken` (`o200k_base`) ile alınmış gerçek token bölünmeleri; softmax yüzdeleri örnek logit değerlerinden hesaplanır; [Spracklen ve ark.](https://arxiv.org/abs/2406.10279) Şekil 3 |
| 2 · Ajan adım adım | İstek, okuma, düzenleme, test, yanıt ve 15 satırlık ajan döngüsü | Claude Code ile küçük bir örnek projede (`notes.py`, `test_notes.py`) alınan oturum kaydı: [ajan-oturumu.json](../slaytlar/varliklar/hafta11/ajan-oturumu.json) (yalnız dosya yolları kısaltıldı) |
| 3 · Üretilen kod | Perry ve ark., LSCBench, Veracode, Lovable CVE-2025-48757, `huggingface-cli` | Makale figürleri, vaka ekran görüntüleri |
| 4 · Ajanın kendisi | Tehlikeli üçlü, Replit, Copilot CVE-2025-53773, Nx s1ngularity | Paylaşım ve araştırma yazılarından ekran görüntüleri, zararlı betikteki özgün prompt |
| 5 · Net öneriler | İstem şablonu, izin dosyası, sandbox, paket ve sır, negatif test, CI kapısı | [Claude Code izin kuralları](https://code.claude.com/docs/en/permissions), CODEOWNERS, `pip-audit`, `semgrep`, `gitleaks` |

Oturum kaydını yenilemek için labın `notes.py` ve `test_notes.py` dosyaları boş bir klasöre kopyalanır, orada `claude -p "<görev>" --output-format stream-json --verbose` çalıştırılır ve çıktı `.runtime/h11_trace_prep.py` ile sadeleştirilir.

Önceki sürümde yer alan Amazon Q, Rules File Backdoor ve Clinejection vakaları ile SWE-agent, Pearce, Peng ve METR figürleri ve lab slaytları (BOLA, SQLi, düzeltme, issue, lab görevi) sunumdan çıkarıldı; lab `lablar/hafta11` altında durur, ayrıntıları bu notun 3. ve 6. bölümlerinde durmaktadır.
