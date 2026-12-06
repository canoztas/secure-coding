# Güvenli Kodlama ve Programlama

**Secure Coding and Programming** · Seçmeli Lisans Dersi · 2026–27 Güz Dönemi
Eğitmen: **Refik Can Öztaş** (Offensive Security, Turknet)

Bu repo ders sunumlarını, lablarını, haftalık özeti ve dönem projesi yönergesini içerir.

**[Ders için anonim geri bildirim formunu aç →](https://forms.gle/UorMFxBT6SKM1qve9)**

## Sunumlar

| Hafta | Konu | Slayt |
|:---:|---|:---:|
| 1 | Giriş, güvenli tasarım ilkeleri ve tehdit modelleme | [HTML](slaytlar/hafta01.html) · [PDF](slaytlar/hafta01.pdf) |
| 2 | SQL injection, command injection, path traversal (directory traversal) ve LFI; ek konular | [HTML](slaytlar/hafta02.html) · [PDF](slaytlar/hafta02.pdf) |
| 3 | HTTP ve durum kodları; cookie, session, XSS ve savunmaları | [HTML](slaytlar/hafta03.html) · [PDF](slaytlar/hafta03.pdf) |
| 4 | Uygulamalı kriptografi: simetrik/asimetrik yöntemler, Diffie–Hellman, TLS, RNG/nonce, hash, HMAC, imza, parola tahmin hızları, rainbow table ve salt | [HTML](slaytlar/hafta04.html) · [PDF](slaytlar/hafta04.pdf) |
| 5 | Kimlik doğrulama: parola saldırıları, güvenli saklama, NIST parola kuralları, Argon2id, MFA ve oturum yönetimi; giriş ve sıfırlama kodları, gerçek vakalar | [HTML](slaytlar/hafta05.html) · [PDF](slaytlar/hafta05.pdf) |
| 6 | Yetkilendirme: IDOR/BOLA/BFLA/BOPLA, şirket ve alan erişimleri, RBAC/ABAC/ReBAC kodları, UUID örneği, gerçek vakalar ve etkileşimli erişim denemesi | [HTML](slaytlar/hafta06.html) · [PDF](slaytlar/hafta06.pdf) |
| 7 | JWT’de simetrik/asimetrik doğrulama ve istemcide saklama; OAuth ve SSO; log toplama, ayrıştırma, grafik ve anomali tespitine giriş; dosya yükleme güvenliği; zafiyet türü–etki ayrımı, bağımsız RCE kapanışı ve Log4Shell örneği | [HTML](slaytlar/hafta07.html) · [PDF](slaytlar/hafta07.pdf) |
| 8–9 (tek ders) | Güvenli yapılandırma, loglama ve hata yönetimi; yazılım tedarik zinciri, SCA/SBOM; SAST/DAST ile zafiyet tespiti ve bulgu triyajı | [HTML](slaytlar/hafta08.html) · [PDF](slaytlar/hafta08.pdf) |
| 10 | AI Security, gerçek vakalarla: LLM, RAG ve ajanların çalışma biçimi; adversarial örnekler (panda, dur levhası, Tesla, robotaksi), veri zehirleme ve backdoor, model tedarik zinciri, eğitim verisi sızıntısı; prompt injection, jailbreak, EchoLeak, ajan güvenliği (ölümcül üçlü, Replit) ve deepfake; OWASP LLM Top 10 2026 ve güvenli AI tasarımı | [HTML](slaytlar/hafta10.html) · [PDF](slaytlar/hafta10.pdf) |
| 11 | AI ile kod yazmak: LLM kodu nasıl yazar (token, softmax, sıcaklık, bağlam penceresi, araç çağrısı), gerçek oturum kaydıyla kod ajanının adım adım çalışması, üretilen kodun güvenliği (Perry, LSCBench, Lovable, hayali paket), ajan saldırı yüzeyi (Replit, Copilot, Nx) ve altı net öneri (istem, izin dosyası, sandbox, paket ve sır, negatif test, CI kapısı) | [HTML](slaytlar/hafta11.html) · [PDF](slaytlar/hafta11.pdf) · [Araştırma notu](arastirma/hafta11-ai-destekli-gelistirme.md) · [Eğitmen notları](arastirma/hafta11-egitmen-notlari.md) |

HTML sürümleri çevrimdışı açılır; ok tuşlarıyla ilerlenir, **F** ile tam ekran açılır.

## Lablar

| Hafta | Lab | Konu |
|:---:|---|---|
| 2 | [Web labı](lablar/hafta02/README.md) | SQL injection, command injection, path traversal (directory traversal); argument injection, SSTI, XXE ve NoSQL ek örnekleri |
| 4 | [Kripto labı](lablar/hafta04/README.md) | Dört rakamlı PIN'e brute force ve hata sayfasından key sızıntısı |
| 5 | [Parola labı](lablar/hafta05/README.md) | User enumeration, password spraying, sızan yedekte sözlük saldırısı, k-anonymity ile sızıntı kontrolü; parola kırma simülatörü |
| 1–7 | [Mini lab: Fatura Masası](lablar/mini-lab/README.md) | SQL enjeksiyonu, kayıt ve alan izinleri, kalıcı XSS, istemci fiyatı, kupon tekrarı, ödeme adımını atlama, JWT payload değiştirme · [Write-up (PDF)](lablar/mini-lab/writeup.pdf) |
| 11 | [AI destekli kodlama labı](lablar/hafta11/README.md) | Kasıtlı zafiyetli not uygulamasında BOLA, SQL injection, bağımsız negatif test ve dolaylı prompt injection |

Kurulum ve çalıştırma adımları: [lablar/README.md](lablar/README.md). Lablar Python ile yerelde çalışır ve kasıtlı zafiyetler içerir; yalnız kendi bilgisayarınızda kullanın.

## Özet: ilk 7 hafta cheat sheet

Her haftaya bir sayfa ayıran 7 sayfalık özet: kavramların Türkçe ve İngilizce karşılıkları, kısaltmalar, kısa kod örnekleri ve akış çizimleri.

[Cheat sheet (PDF)](ozetler/hafta01-07-cheat-sheet.pdf)

## Dönem projesi

[Zafiyet Analiz: proje yönergesi (PDF)](proje/zafiyet-analiz.pdf) · [HTML](proje/zafiyet-analiz.html) · [LaTeX kaynağı](proje/zafiyet-analiz.tex)

**[Proje konunu bildir: Konu Bildirim Formu →](https://forms.gle/BWrEbR3Rkev5CSZb7)** Formda ad soyad, okul, bölüm, numara, proje konusu, CVE numarası (CVE yoksa vakayı anlatan blog, rapor veya haber bağlantısı) ve uygulama/sistem/ürün adı ile sürümü istenir.

Bireysel çalışma; lab kurulumu, zafiyeti yeniden üretme ve düzeltme sonrası tekrar deneme. Teslim: sayfa sınırı olmayan ayrıntılı PDF rapor, 10–15 dakikalık anlatım videosu ve lab dosyaları. Rapor ve videoda zafiyetin tanımı, root cause, güvenlik etkisi, yeniden üretim ve fix'in doğrulanması açıklanır. Gerçek bir CVE veya Facebook/Instagram gibi uygulamalarda yayımlanmış bir vaka seçilebilir. Web, masaüstü ve mobil uygulamalar, API’ler, embedded sistemler, IoT cihazları ve firmware bileşenleri kapsam dahilindedir. Konu seçiminde mümkün olduğunca yaygın kullanılan, popüler ürünlere veya bilinen güvenlik vakalarına öncelik verilmelidir. Tarih sınırı yoktur; eski konular da popüler bir ürüne veya bilinen bir vakaya ilişkin olması hâlinde seçilebilir. Kapalı kaynak uygulamalar için yapay zekâ desteğiyle temsili lab hazırlanabilir; reverse engineering ile inceleme ve fix geliştirme de isteğe bağlıdır. GitHub reposu tavsiye edilir; repo CV'de bir portföy projesi olarak paylaşılabilir. Video YouTube veya Google Drive bağlantısıyla sunulabilir; eğitmenden ek erişim isteği gerektirmemelidir. Detaylı sorular ve konu uygunluğu için [canoztas.sektorkampuste@gmail.com](mailto:canoztas.sektorkampuste@gmail.com) adresine yazılabilir. Proje dönem notunun %20'sidir. Konu seçimi yukarıdaki form ile bildirilir; teslim tarihleri ve teslim kanalı ders duyurusunda açıklanacaktır.

## Lisans

Slaytlar [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.tr) ile paylaşılır. Slaytlardaki kurum logoları ve üçüncü taraf görseller bu lisansın kapsamı dışındadır.
