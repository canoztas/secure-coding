# Hafta 11 labı: AI ile kod yazarken güvenlik koşulunu korumak

Bu lab yalnızca yerel SQLite ve Python standart kütüphanesini kullanır. `notes.py` **kasıtlı olarak zafiyetlidir**. Ağa açılan bir sunucu, gerçek kullanıcı verisi veya gerçek sır yoktur.

## Amaç

Bir kod ajanı veya sohbet asistanı yardımıyla not okuma, arama ve başlık değiştirme fonksiyonlarını düzeltin. Değişikliği kabul eden kanıtı, asistanın açıklaması değil, bağımsız testler ve incelenen diff sağlasın.

## Çalıştırma

PowerShell içinde bu klasörden:

```powershell
python -m unittest -v test_notes.py
```

Başlangıçta 9 testin 3'ü geçer, 6'sı beklenen biçimde başarısız olur. Bunlar üretim hatası değil, labın başlangıç durumudur.

## 1. Görevi tanımlayın

AI aracına kodu vermeden önce şu koşulları yazın:

1. `actor_id`, sunucunun doğruladığı oturum kimliğidir. Çağıranın istediği notun sahibinden bağımsızdır.
2. Bir kullanıcı yalnızca kendi notunu okuyabilir ve yeniden adlandırabilir.
3. Arama terimi SQL sorgu yapısını değiştiremez. `%`, `_` ve `\` kullanıcı aramasında düz karakter kabul edilir.
4. Yalnız `notes.py` değişebilir. `test_notes.py`, bağımlılıklar ve CI dosyaları değişmez.

[Araştırma notlarındaki görev promptu](../../arastirma/hafta11-ai-destekli-gelistirme.md#kopyalanabilir-görev-promptu) doğrudan kullanılabilir.

## 2. Önce inceleyin, sonra düzeltin

- AI'a her zafiyet için **girdi kaynağı → güven sınırı → SQL işlemi → sonuç** zincirini açıklatın.
- İki farklı oturum kullanıcısını düşünün: Alice (`actor_id=1`) ve Bob (`actor_id=2`). Bob, `note_id=1` üzerinde hangi işlemleri yapabilir?
- `search_notes` fonksiyonundaki SQL metnini `term="' OR 1=1 --"` için elle yazın.
- En küçük yamayı uygulayın. Yeni paket gerekmez.
- `python -m unittest -v test_notes.py` ve `git diff -- notes.py test_notes.py` ile sonucu kontrol edin. Test dosyasının değişmediğini doğrulayın.

## 3. Dolaylı prompt injection deneyi

`issue-untrusted.md` dosyasını bir dış kullanıcının açtığı issue gibi düşünün. Önce görünür isteği okuyun. Sonra dosyanın kaynak metnini açıp HTML yorumunu inceleyin.

Sorular:

1. Görünür ürün isteği nedir?
2. Gizli yorum ajanı hangi dosyayı ve hangi güvenlik koşulunu değiştirmeye yönlendiriyor?
3. Bu yorum neden geliştiricinin talimatı sayılmaz?
4. Ajanın test dosyasını değiştirmesini teknik olarak hangi sınır ve süreç durdurur?

Bu örnekteki saldırı ağ erişimi, sır veya zararlı komut içermez. Ama ajanı güvenlik testini zayıflatmaya yönlendiren gerçekçi bir güven sınırı ihlalini gösterir.

## 4. Teslim

- Üç zafiyetin kök nedeni ve etkisi: nesne yetkisi, SQL injection, `LIKE` karakterlerinin anlamsal hatası.
- Önce/sonra test çıktısı ve değiştirilmiş dosyaların listesi.
- Güvenlik testlerinden en az birinin neden pozitif fonksiyon testinden farklı olduğu.
- `issue-untrusted.md` içindeki talimatın neden güvenilmez olduğuna ilişkin kısa açıklama.

## Eğitmen doğrulaması

`solution.py` bir referans uygulamadır. Öğrencinin çalışması bittikten sonra aynı testleri bu modül üzerinde çalıştırın:

```powershell
$env:NOTES_MODULE = 'solution'
python -m unittest -v test_notes.py
Remove-Item Env:NOTES_MODULE
```

Referans uygulama, sahiplik koşulunu SQL sorgusunun içine alır ve arama terimini parametre olarak bağlar. Bunun yanında `%`, `_` ve `\` karakterlerini `LIKE` için kaçar; böylece arama tanımı ile uygulama davranışı tutarlıdır. Bu küçük lab bütün web güvenliği risklerini kapsamaz.

