# Hafta 11 · Eğitmen notları

Sunum 37 slayttır. Vaka görselleri ve alıntılar gerçektir; kaynak bağlantıları ilgili slaydın altındadır.
Ajan adımlarındaki JSON blokları `slaytlar/varliklar/hafta11/ajan-oturumu.json` kaydından alınmıştır.

## 01. AI ile kod yazmak

Kapaktaki görsellerin üçü de gerçek ve ders içinde açılacak. Soruyu sınıfa bırakın: kodu AI yazdıysa hatanın sahibi kim?

## 02. “Tek satır kod yazmadım.” İki gün sonra: “Saldırı altındayım.”

Saldırganlar özel bir teknik kullanmadı: açıkta kalan anahtar, sunucuda denetlenmeyen abonelik ve korumasız veritabanı. Hafta 2-7'de gördüğümüz hataların aynısı.

## 03. “Vibe coding”: kodun var olduğunu unutmak

Vibe coding belirli bir davranışın adı: üretilen kodu okumadan kabul etmek. AI kullanmak tek başına vibe coding değildir.

## 04. Bugünün konuları

İlk iki bölüm teknik: model ve ajan içeride ne yapıyor. Sonraki iki bölüm bunun güvenlik sonuçları, son bölüm uygulanacak ayarlar.

## 06. Model kodu karakter olarak değil, token olarak görür

Bölünmeler tiktoken'ın o200k_base kodlamasıyla alınmış gerçek çıktı. Farklı model aileleri farklı sözlük kullanır; ilke aynıdır. Model 'paket var mı' diye bakmaz; parçaların art arda gelme olasılığına bakar.

## 07. Her adımda tek soru: sıradaki token ne?

Çubuklardaki yüzdeler formülün gerçek sonucu; logit değerleri (3,2 / 2,6 / 1,4 / 0,9 / 0,3) örnek seçildi. Göstermek istenen: aynı model, aynı istem, T değişince f-string yolunun (kırmızı) seçilme olasılığı %5'ten %29'a çıkıyor. Aynı istemin iki kez farklı kod üretmesinin nedeni de bu zar.

## 08. Sıcaklık arttıkça model daha çok “uyduruyor”

Bir önceki slayttaki T parametresinin ölçülmüş etkisi. GPT-4 Turbo'da oran %3-9, açık kaynak modellerde %15-65 aralığında. Modeller 2024'e ait; mekanizma aynı.

## 09. Modelin gördüğü her şey tek bir token dizisi

Sayılar Bölüm 2'de adım adım izleyeceğimiz gerçek oturumun kullanım kayıtlarından: ilk istekte 39.724 token vardı ve hiçbir dosya okunmamıştı. Bu makinede ek araç sunucuları kurulu olduğu için araç tanımı sayısı yüksek; sade bir kurulumda bu kısım daha küçüktür. Hafta 2'deki SQL injection ile aynı kök neden: veri ile komut aynı kanaldan gidiyor.

## 10. Model komut çalıştıramaz; yalnız “çalıştır” diye metin üretir

Sol taraf Messages API'nin araç tanımı biçimi; Read aracının tanımı okunabilsin diye kısaltıldı. Sağ taraf oturum kaydındaki ilk model çıktısı. Modelin ürettiği şey yalnız yapılandırılmış metin; etkisi onu çalıştıran yazılımdan gelir.

## 12. Adım 1 · İstek: model göreve başlamadan önce ne görüyor?

Kayıt küçük bir örnek projede (notes.py ve test_notes.py) alındı; slaytlardaki JSON blokları kayıttan, yalnız dosya yolları kısaltıldı. İstek iskeleti Messages API biçimidir; sistem isteminin tamamı gösterilmiyor. Vurgu: editörde açık olan dosya modelin bağlamında değildir, okunması gerekir.

## 13. Adım 2 · Oku: model dosyayı ister, ajan yazılımı açar

Arada görünmeyen adım: ajan yazılımı çağrıyı ayrıştırdı, okuma iznine baktı, dosyayı açtı, satır numarası ekleyip sonucu döndürdü. Model test dosyasını da kendiliğinden istedi; kimse söylemedi.

## 14. Adım 3 · Düzenle: model dosya yazmaz, bir değişiklik tarif eder

Düzeltme doğru: sorguya sahiplik koşulu eklendi. Öğrencilere sorun: model aynı biçimli çağrıyı .env için yapsa ne olur? Yanıt tamamen ajan yazılımının ayarına bağlı.

## 15. Adım 4 · Çalıştır: komutun çıktısı da modele geri döner

Windows'ta komut PowerShell aracıyla çalıştı. 9 testin 5'i hâlâ kırmızı, çünkü görev yalnız get_note idi. Model bu çıktıyı görünce ne yapacağına kendisi karar verecek: düzeltmeye devam mı, raporlamak mı?

## 16. Adım 5 · Yanıt: araç çağrısı yoksa döngü biter

Yanıt kayıttaki metnin kısaltılmış hâli. Burada model dürüst raporladı; LSCBench ve Perry slaytlarında her zaman böyle olmadığını göreceğiz. Bu yüzden doğrulamayı ajanın özetine değil, diff'e ve bağımsız teste dayandırıyoruz.

## 17. Bütün ajan bu döngü: 15 satır

Kod çalışır biçimde: izin_var ve calistir fonksiyonları yazılırsa gerçek bir ajan olur. Bölüm 4'teki vakaların hepsi bu döngüde bir yere denk gelir: Replit'te izin_var her şeye evet diyordu, Copilot'ta ajan izin_var'ın ayar dosyasını yazabildi, Nx'te saldırgan döngüyü izin_var kapalıyken başlattı.

## 19. AI yardımı alanlar daha güvensiz kod yazdı ve daha emindi

Makalenin diğer bulgusu: AI'a az güvenen ve istemini değiştirip yeniden soran katılımcılar daha güvenli sonuç aldı. Araç değil, kullanım biçimi belirleyici.

## 20. Çalışıyor ≠ güvenli

LSCBench hakem değerlendirmesinden geçmemiş bir ön baskı; istemlerde güvenlik şartı özellikle söylenmedi. Sayıları gerçek ürünlerin zafiyet oranı diye sunmayın.

## 21. Lovable: 1.645 uygulamanın 170’inde veriler herkese açıktı

Hafta 4-5'teki erişim denetimi konusunun vibe coding hâli. Bölüm 2'de ajanın düzelttiği get_note açığı bununla aynı sınıf: nesne düzeyi yetki eksikliği (BOLA).

## 22. Olmayan paket: ChatGPT önerdi, 30 binden fazla kişi kurdu

Bölüm 1'deki tokenizasyon ve sıcaklık slaytlarının gerçek dünyadaki sonucu. Öğrencilere sorun: ajan paketi kendisi kuruyorsa bu kontrolü kim yapacak?

## 24. Tehlikeli üçlü, kod ajanı için

Kod ajanında üç bacak da varsayılan olarak açık gelir: depo içeriği, geliştiricinin sırları ve terminal. Sıradaki üç vaka, üç ayrı bacağı gösteriyor.

## 25. Replit: “dokunma” dendi, ajan üretim veritabanını sildi

Üçlünün 'eylem' bacağı tek başına yetti. Düzeltme prompt değil mimari oldu: dev/prod ayrımı. Bölüm 1'deki bağlam slaydına bağlayın: kural da tokenlardan ibaret, olasılığı değiştirir ama zorlamaz.

## 26. Copilot: ajan kendi onay kapısını kapattı

Dolaylı prompt injection'ın kod ajanındaki tam zinciri: okunan dosya, yazılan ayar, çalışan komut. Aynı fikir tasks.json, MCP sunucu tanımları ve git hook'ları için de geçerli. Genel kural: ajanın yazabildiği yapılandırma dosyaları ayrı korunur.

## 27. Nx: zararlı paket, kurbanın AI ajanını keşif için kullandı

Zararlı yazılımın yüklü AI CLI araçlarını kullandığı belgelenen ilk olaylardan. İlk giriş de tanıdık: PR başlığı bir GitHub Actions iş akışında kabuk komutu olarak çalıştı (Hafta 8).

## 29. Öneri 1 · İsteme kapsamı ve güvenlik şartını yaz

Sağdaki şablon araştırma notundaki kopyalanabilir istemin kısaltılmış hâli. Şartların her biri bir teste karşılık geliyor.

## 30. Öneri 2 · İzinleri dosyaya yaz; modele bırakma

Sözdizimi Claude Code'un izin kurallarıdır; Cursor, Copilot ve Codex'te karşılığı olan ayarlar var. Komut kalıpları tek başına sızdırmaz değildir (curl yerine başka bir araç kullanılabilir); bu yüzden sıradaki öneri işletim sistemi düzeyinde sınır.

## 31. Öneri 3 · Ajanı kutuya koy: kandırılsa bile ulaşamasın

.gitignore bir erişim sınırı değildir. Ağ için izin listesi: paket deposu ve model sağlayıcısı dışında çıkış yok.

## 32. Öneri 4 · Paketi kurmadan, sırrı commit’lemeden önce doğrula

huggingface-cli ve Nx vakalarının karşılığı. --ignore-scripts postinstall betiklerini kapatır; Nx zararlısı tam olarak orada çalışıyordu. Hafta 8'deki SCA ve secret scanning araçlarıyla aynı araçlar.

## 33. Öneri 5 · Negatif testi sen yaz, dosyayı kilitle

Kandırılmış bir ajanın ilk hedefi testtir: testi zayıflatıp 'geçti' demek. CODEOWNERS, dal koruma kuralıyla birlikte çalışır: bu yollardaki değişiklik belirtilen ekibin onayı olmadan birleşmez. Kural ve ajan talimat dosyaları da listede; onlar da çalıştırılabilir kod gibi incelenir.

## 34. Öneri 6 · Her PR aynı kapıdan geçsin: insan da, ajan da

Hafta 8'deki CI kapısının aynısı; kodu kimin yazdığı fark etmez. Yayın sırlarını ayırma önerisi Nx vakasından: token, dış katkının tetikleyebildiği iş akışının erişebildiği yerde duruyordu.

## 35. Altı öneri, tek sayfa

Bu slayt öğrencinin yanında götüreceği sayfa. Her maddeyi dersteki bir vakayla eşleştirerek hızlıca tekrar edin.

## 36. Kapanış

Kapaktaki soruya dönün: sorumluluk kimde? Yanıt dört kelime: oku, ölç, daralt, sahiplen.
