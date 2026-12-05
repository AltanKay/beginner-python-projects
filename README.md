
**PROJE 2**

Bu Kodda Neler Öğrendik?
input(): Kullanıcıdan klavye yoluyla veri alır.

int(): input ile alınan metin (string) verisini matematiksel işlemler yapabilmek için tam sayıya dönüştürür.

if / else: Belirli şartlara göre kodun farklı yollardan gitmesini sağlar.

F-string (f"..."): Metinlerin içine değişkenleri süslü parantez {} içinde kolayca yerleştirmemizi sağlar.


**PROJE 3**

Bu Kodda Hangi Yeni Özellikleri Öğrendik?
replace("eski", "yeni"): Metin içerisindeki belirli karakterleri değiştirmek veya kaldırmak için kullanılır (boşlukları silmek için işimize yaradı).

split(): Cümleyi boşluklardan keserek kelimeleri bir liste (list) haline getirir.

set(): Tekrar eden kelimeleri teke düşürerek sadece eşsiz (benzersiz) kelimelerin kalmasını sağlar.

max(words, key=len): Listedeki kelimeler arasında len (uzunluk) ölçütüne göre en büyük olanı (en uzun kelimeyi) bulur.

Parça Parça İnceleme:
for w in words (Döngü):

words listesinin içindeki kelimeleri sırasıyla teker teker alır ve geçici olarak w değişkenine atar.

w.lower() (Küçük Harfe Çevirme):

Kelimenin içindeki tüm harfleri küçük harfe dönüştürür.

Neden önemli? Eğer cümlede hem "Python" hem de "python" geçiyorsa, bilgisayar bunları normalde farklı kelimeler olarak algılar. .lower() kullanarak "Python" ve "python" kelimelerini tamamen aynı hale getirip birleştirmesini sağlarız.

set(...) (Küme Yapısı):

Python'daki set (küme) veri tipi, içinde asla aynı elemandan birden fazla bulundurmaz.

Eğer cümlede "elma" kelimesi 3 kez geçiyorsa, set yapısı otomatik olarak bu tekrarları siler ve geriye sadece bir tane "elma" bırakır.

**PROJE 4:**

Bu Kodda Hangi Yeni Özellikleri Öğrendik?

Dictionary ({key: value}): 
Anahtar ve değer çiftleriyle veri saklar. Örneğin "apple" anahtarı ürün adı, 3 değeri ise fiyatıdır.

in Operatörü: 
Bir kelimenin sözlüğün içinde olup olmadığını hızlıca kontrol etmemizi sağlar (item in products).

.append(): 
Boş bir listeye (basket = []) yeni ürünler eklemek için kullanılır.

', '.join(basket): 
Liste içindeki kelimeleri aralarına virgül ve boşluk ekleyerek düz bir yazı haline getirir.


**PROJE 5**

Bu Kodda Hangi Yeni Özellikleri Öğrendik?

İç İçe Döngüler (Nested Loops): 
Hem öğrenci sayısını dönmek için dışarıda, hem de her öğrencinin 3 notunu tek tek sormak için içeride bir for döngüsü kullandık.

sum() ve len(): 
sum(grades) listedeki tüm notları toplar, len(grades) ise not sayısına bölererek kusursuz bir ortalama (average) elde etmemizi sağlar.

{average:.2f}: 
Ondalıklı sayıların virgülden sonra sadece 2 basamağını göstermek için biçimlendirme (formatting) yaptık (Örn: 76.6666 yerine 76.67).

.items(): 
Bir sözlüğün içindeki tüm anahtar (key) ve değer (value) çiftlerini aynı anda döngüde kullanmamızı sağlar.

**highest_avg = -1 ifadesi,**
döngü içinde en yüksek ortalamayı bulabilmek için bir başlangıç referans noktası (eşik değer) belirlemek amacıyla kullanılır.

Bunun mantığını şu şekilde adım adım açıklayabiliriz:

Karşılaştırma Yapabilmek İçin Bir "İlk Değer" Gerekir:
Kodun devamındaki if average > highest_avg: satırında, her öğrencinin ortalamasını daha önce bulunan en yüksek ortalamayla karşılaştırıyoruz. Bu karşılaştırmayı ilk öğrenci için de yapabilmemiz, hafızada başlangıçta karşılaştıracak bir sayı olması gerekir.

Neden 0 Değil de -1?
Öğrenci notları ve dolayısıyla ortalamalar en kötü ihtimalle 0 olur (0'ın altında bir not ortalaması olamaz).

Eğer başlangıç değerini 0 yapsaydık ve ilk öğrencinin ortalaması 0 olsaydı, 0 > 0 koşulu yanlış (False) döneceği için ilk öğrenciyi "en yüksek" olarak kaydetmeyebilirdi.

-1 sayısı, olabilecek en düşük olası ortalamadan bile küçüktür. Bu sayede ilk hesaplanan ortalama kaç olursa olsun (örneğin 40, 50 veya 80), -1'den büyük olacaktır.

Döngü Nasıl Çalışır?

Döngü ilk öğrenciye geldiğinde (diyelim ki ortalaması 75), 75 > -1 şartı doğru (True) olur.

highest_avg değeri -1'den silinir ve yerine ilk öğrencinin ortalaması (75) yazılır.

Sonraki öğrenciler geldikçe, sadece 75'ten daha büyük ortalamalar bu değeri günceller.

Kısacası, -1 sadece "henüz kimseyle karşılaştırma yapılmadı, o yüzden geçici olarak en küçük ihtimali veriyorum" demek için kullanılan güvenli bir başlangıç numarasıdır!

**--PROJE 6--**

final projesi! 
Proje 6: Mini Kütüphane Yönetim Sistemi (Mini Library Management System) ile şimdiye kadar öğrendiğimiz sözlükleri (dictionary), kümeleri (set), döngüleri ve koşul yapılarını gerçek bir uygulama mantığıyla (menü sistemi) birleştiriyoruz.

Bu Kodda Hangi Yeni Özellikleri Öğrendik ?
while True Döngüsü: Kullanıcı "Çıkış" (5) seçeneğini seçene kadar programın kapanmamasını ve sürekli menüyü göstermesini sağlar.

break Komutu: Döngüyü aniden sonlandırmak (programdan çıkmak) için kullanılır.

set Metotları (.add() ve .discard()): Ödünç alınan kitapları bir küme içerisinde takip etmek ve iade edildiğinde güvenle listeden çıkarmak için kullanıldı.

title() Fonksiyonu: Ekrana yazdırırken kitap isimlerinin baş harflerini büyük yapmak için kullanışlı bir string metodudur.

Bu projeyle birlikte Python'daki temel veri yapılarını (listeler, sözlükler, kümeler), döngüleri, koşulları ve fonksiyonel kod yazımını harika bir şekilde pratik etmiş olduK.