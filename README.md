
PROJE 2
Bu Kodda Neler Öğrendik?
input(): Kullanıcıdan klavye yoluyla veri alır.

int(): input ile alınan metin (string) verisini matematiksel işlemler yapabilmek için tam sayıya dönüştürür.

if / else: Belirli şartlara göre kodun farklı yollardan gitmesini sağlar.

F-string (f"..."): Metinlerin içine değişkenleri süslü parantez {} içinde kolayca yerleştirmemizi sağlar.


PROJE 3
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

PROJE 4:

Bu Kodda Hangi Yeni Özellikleri Öğrendik?

Dictionary ({key: value}): 
Anahtar ve değer çiftleriyle veri saklar. Örneğin "apple" anahtarı ürün adı, 3 değeri ise fiyatıdır.

in Operatörü: 
Bir kelimenin sözlüğün içinde olup olmadığını hızlıca kontrol etmemizi sağlar (item in products).

.append(): 
Boş bir listeye (basket = []) yeni ürünler eklemek için kullanılır.

', '.join(basket): 
Liste içindeki kelimeleri aralarına virgül ve boşluk ekleyerek düz bir yazı haline getirir.
