#downtown cinema

Bu metin, **Downtown Cinema** için geliştirilecek konsol tabanlı bir **Sinema Biletleme ve İkram Yönetimi Sistemi**nin proje briefidir. Çalışma her açılışta sıfırdan başlar; internet, veritabanı veya dosya kaydı yoktur.

### 1. Temel Özellikler (1–7)

* **Film Yönetimi:** Yeni film ekleme; her film için başlık, türler (birden fazla olabilir ama **tekrar etmemeli** -> `set` / küme mantığına uygun) ve seans bilgileri (başlangıç saati, bilet fiyatı, kalan/toplam koltuk sayısı).
* **Film Arama:** Türe göre veya belirli bir maksimum bilet fiyatının altındaki seanslara göre eşleşen filmleri listeleme.
* **Bilet Rezervasyonu:** Film, seans ve koltuk adedi seçimi. Yeterli boş koltuk yoksa rezervasyonu reddetme.
* **İkram (Snack Bar) Siparişi:** Mevcut menüden ürün ve adet ekleyerek siparişi genişletme.
* **Ödeme ve Kapatma (Checkout):**
* Bilet tutarı + ikram tutarı = ara toplam.
* Ücret politikasına göre vergi/komisyon ekleme.
* Kalem kalem fiş yazdırma.
* Seanstaki kalan koltuk sayısını düşürme ve satılan bilet sayısını artırarak popülerlik kaydını güncelleme.
* Siparişi müşterinin geçmişine kaydetme.


* **Müşteri Geçmişi:** Müşteriye ait geçmiş tüm siparişleri getirme.
* **Popülerlik Raporu:** Satılan bilet sayısına göre en çok satan filmleri sıralı gösterme.

---

### 2. Ücret Politikası (Fee Policy) — Kritik Kural

Üç ücret **üst üste** ve **sırayla** eklenir; hepsi ilk ara toplam üzerinden ayrı ayrı hesaplanıp toplanmaz:

1. **%5 servis ücreti:** `ara_toplam` üzerine eklenir.
2. **%2 rezervasyon ücreti:** Servis ücreti eklenmiş tutar üzerine eklenir.
3. **%1 şehir vergisi:** İlk iki ücret eklendikten sonraki tutar üzerine eklenir.

Matematiksel olarak her adımda mevcut tutarı sırasıyla `1.05`, `1.02` ve `1.01` ile çarpmak anlamına gelir. İpucu da bu *"önceki sonucun üzerine aynı mantıkla bir sonraki adımı uygulama"* yapısına dikkat çekiyor; bunu istersen bir döngüyle (ücret oranları listesi üzerinden) istersen de ayrı bir fonksiyon/özyinelemeli yaklaşımla temiz şekilde kurgulayabilirsin.

### Projenin bu ikinci kısmı; fişin nasıl görüneceğini, programın hangi hatalı girişlerde çökmemesi gerektiğini ve hocanın senden beklediği **teknik zorunlulukları** netleştiriyor.

---

### 1. Örnek Fiş (Sample Receipt)

Ödeme sonunda ekrana düzenli, hizalı kolonlar halinde tek tek kalemlerin ve toplamların basılması gerekiyor:

* Müşteri adı, film adı ve seans saati görünmeli.
* Biletler (`adet x fiyat`) ve seçilen snack bar ürünleri (`ürün x adet`) ayrı satırlarda tutarlarıyla yazılmalı.
* Alt toplam (**Subtotal**) ve üst üste eklenen ücretler sonrası genel toplam (**Total with fees**) gösterilmeli.
* Hizalamada Python'da f-string genişlik ayarları (`:<20`, `:8.2f` gibi) işini çok kolaylaştırır.

---

### 2. Kesinlikle Yaşanmaması Gereken Durumlar (Hata Yönetimi)

Personel yanlış veri girdiğinde program `KeyError`, `IndexError` veya `ValueError` verip kapanmamalı; bunun yerine kısa ve anlaşılır bir uyarı mesajı verip akışı sürdürmeli:

* **Yetersiz koltuk:** Kalan koltuktan fazla bilet istenirse rezervasyon reddedilmeli.
* **Filmi seçilmemiş sipariş:** Seçili bir film/seans olmadan ödeme (checkout) yapılmaya çalışılırsa engellenmeli.
* **Olmayan müşteri veya film:** Sistemde kayıtlı olmayan bir isim veya film girildiğinde hata fırlatmak yerine bilgilendirme mesajı çıkmalı.
* **Eşleşmeyen tür araması:** Sistemde olmayan bir tür arandığında program bozulmadan `"No results"` benzeri bir mesaj göstermeli.

---

### 3. İhtiyaç Olmayanlar (Kapsam Dışı)

 
* Dosya okuma/yazma (`open`, `.json`, `.csv`, `.txt` vb. kesinlikle kullanılmayacak).
* Grafik arayüz (GUI) veya web sayfası (sadece konsol/metin menüsü).
* Gerçek online ödeme entegrasyonu.

---

### 4. Eğitmenin Teknik Zorunlulukları

Kodunu yazarken şu kuralları mutlaka karşılaman gerekiyor:

* **4 temel veri yapısı anlamlı yerlerde kullanılmalı:**
* `dict` (sözlük): Filmler, menüler veya müşteri geçmişleri için anahtar-değer eşleşmelerinde.
* `list` (liste): Seans listeleri, sipariş kalemleri veya sıralı raporlarda.
* `tuple` (demet): Sabit kalan bir kayıt veya `(ürün, adet, fiyat)` gibi değiştirilmeyecek birleşik verilerde.
* `set` (küme): Bir filmin tekrar etmeyen türlerinde (`{"Action", "Sci-Fi"}`).


* **En az 12 ayrı fonksiyon:** Her fonksiyonun tek ve net bir görevi olmalı (örneğin film ekleme, tür arama, fiyat arama, koltuk kontrolü, fiş yazdırma, popülerlik raporu gibi).
* **1 özyinelemeli (`recursive`) fonksiyon:** Ücret politikasındaki *"önceki tutara sırayla bir sonraki oranı uygula"* mantığı için kendini çağıran bir fonksiyon yazabilirsin.
* **En az birer kez `lambda`, `map()`, `filter()` ve `reduce()`:** (`reduce` için `from functools import reduce` gerekir; örneğin kalem tutarlarını toplamak veya sıralama/filtreleme/dönüştürme adımlarında kullanabilirsin.)
* **Dosya işlemi yok:** Kodun hiçbir yerinde dosya açma/kaydetme bulunmamalı.

Downtown Cinema projesi için hem müşteri gereksinimlerini karşılayan hem de eğitmenin teknik kısıtlarını (`dict`, `list`, `tuple`, `set`, en az 12 fonksiyon, `recursive` ücret hesabı, `lambda`, `map()`, `filter()`, `reduce()`, dosya işlemi yok) sağlayan sade ve düzenli bir mimari kurgulayabiliriz.

---

### 1. Veri Modeli (Hangi Yapı Ne İçin?)

Program çalışırken tüm durumu bellek içinde tutacak ana yapılar:

* **`movies` (`dict`):** Film adı anahtar (`str`), değeri ise filmin bilgilerini tutan sözlük olur:
* `"genres"`: `set` — Tekrar etmeyen türler (`{"Sci-Fi", "Comedy"}`).
* `"showtimes"`: `list` of `dict` — Her seans için `{"time": "19:30", "price": 10.0, "seats": 50}` ve satılan bilet takibi için `"sold": 0`.


* **`snack_menu` (`dict`):** Ürün adı anahtar (`str`), birim fiyatı (`float`) değer olur (`{"Popcorn (Large)": 6.0, "Cola": 3.5}`).
* **`customers` (`dict`):** Müşteri adı (`str`) anahtar, değeri ise geçmiş siparişlerin `list`esi olur.
* **Aktif Sipariş (`dict`):** O an işlem yapılan müşterinin geçici sepeti:
* `"customer"`: `str` veya `None`
* `"movie"`: `str` veya `None`
* `"showtime_idx"`: `int` veya `None`
* `"tickets"`: `int`
* `"snacks"`: `list` of `tuple` — Değişmeyecek sipariş kalemleri, örneğin `[("Popcorn (Large)", 1, 6.0), ("Cola", 2, 3.5)]`.



---

### 2. 12 Fonksiyonluk Modüler Yapı

Her fonksiyonun tek bir sorumluluğu olacak şekilde ayrılmış liste:

1. **`add_movie(movies, title, genres, showtimes)`:** Yeni film ekler; türleri `set` içine alır, seansları listeye kaydeder.
2. **`find_by_genre(movies, genre)`:** `filter()` ve `lambda` kullanarak verilen türe sahip filmleri döndürür.
3. **`find_by_max_price(movies, max_price)`:** `filter()` ile `max_price` altında seansı olan filmleri bulur.
4. **`start_order(order, customer_name, customers)`:** Yeni sipariş başlatır ve müşteri kaydı yoksa `customers` sözlüğünde oluşturur.
5. **`select_tickets(movies, order, movie_title, showtime_idx, qty)`:** Film/seans varlığını ve `seats` yeterliliğini kontrol eder; yetersizse uyarı döndürür.
6. **`add_snack(snack_menu, order, item_name, qty)`:** Menüde ürün varsa `(item_name, qty, price)` şeklinde `tuple` olarak siparişe ekler.
7. **`calculate_subtotal(order)`:** Bilet tutarı ile snack kalemlerini (`map()` ve `reduce()` kullanarak) toplayıp ara toplamı hesaplar.
8. **`apply_fees_recursive(amount, rates, index=0)`:** Özyinelemeli (`recursive`) fonksiyondur; `rates = (0.05, 0.02, 0.01)` demetindeki her oranı sırayla `amount * (1 + rate)` şeklinde uygulayıp sonraki adıma aktarır.
9. **`finalize_booking(movies, order, customers, final_total, subtotal)`:** Seçili film/seans varsa kalan koltuğu azaltır, satılan bilet sayısını artırır, siparişi müşteri geçmişine ekler ve aktif siparişi sıfırlar.
10. **`format_receipt(order_record, subtotal, total_with_fees)`:** Hizalı kolonlarla fiş metnini üretir.
11. **`get_customer_history(customers, customer_name)`:** Müşteri varsa geçmiş siparişlerini listeler, yoksa anlaşılır mesaj verir.
12. **`get_popularity_report(movies)`:** Filmleri toplam satılan bilete göre çoktan aza sıralayıp rapor üretir.

*(İsteğe bağlı olarak konsol giriş-çıkış menüsünü yöneten `main()` fonksiyonunu da en alta koyabilirsin.)*

---

### 3. Kritik Noktalarda Kısa Örnekler

**Özyinelemeli Ücret Hesabı (`recursive`):**

```python
FEE_RATES = (0.05, 0.02, 0.01)

def apply_fees_recursive(amount, rates=FEE_RATES, idx=0):
    if idx == len(rates):
        return amount
    updated = amount * (1 + rates[idx])
    return apply_fees_recursive(updated, rates, idx + 1)

```

**`map()`, `filter()` ve `reduce()` Kullanımı:**

```python
from functools import reduce

# Snack kalemleri: [("Cola", 2, 3.5), ...] -> her kalemin tutarı map ile, toplamı reduce ile
snack_totals = list(map(lambda item: item[1] * item[2], order["snacks"]))
snack_sum = reduce(lambda acc, val: acc + val, snack_totals, 0.0)

# Belirli türdeki filmleri filter ile süzme
matching_titles = list(
    filter(lambda title: target_genre.lower() in {g.lower() for g in movies[title]["genres"]}, movies.keys())
)

```

Downtown Cinema projesi için hem müşteri gereksinimlerini karşılayan hem de eğitmenin teknik kısıtlarını (`dict`, `list`, `tuple`, `set`, en az 12 fonksiyon, `recursive` ücret hesabı, `lambda`, `map()`, `filter()`, `reduce()`, dosya işlemi yok) sağlayan sade ve düzenli bir mimari kurgulayabiliriz.

---

### 1. Veri Modeli (Hangi Yapı Ne İçin?)

Program çalışırken tüm durumu bellek içinde tutacak ana yapılar:

* **`movies` (`dict`):** Film adı anahtar (`str`), değeri ise filmin bilgilerini tutan sözlük olur:
* `"genres"`: `set` — Tekrar etmeyen türler (`{"Sci-Fi", "Comedy"}`).
* `"showtimes"`: `list` of `dict` — Her seans için `{"time": "19:30", "price": 10.0, "seats": 50}` ve satılan bilet takibi için `"sold": 0`.


* **`snack_menu` (`dict`):** Ürün adı anahtar (`str`), birim fiyatı (`float`) değer olur (`{"Popcorn (Large)": 6.0, "Cola": 3.5}`).
* **`customers` (`dict`):** Müşteri adı (`str`) anahtar, değeri ise geçmiş siparişlerin `list`esi olur.
* **Aktif Sipariş (`dict`):** O an işlem yapılan müşterinin geçici sepeti:
* `"customer"`: `str` veya `None`
* `"movie"`: `str` veya `None`
* `"showtime_idx"`: `int` veya `None`
* `"tickets"`: `int`
* `"snacks"`: `list` of `tuple` — Değişmeyecek sipariş kalemleri, örneğin `[("Popcorn (Large)", 1, 6.0), ("Cola", 2, 3.5)]`.



---

### 2. 12 Fonksiyonluk Modüler Yapı

Her fonksiyonun tek bir sorumluluğu olacak şekilde ayrılmış liste:

1. **`add_movie(movies, title, genres, showtimes)`:** Yeni film ekler; türleri `set` içine alır, seansları listeye kaydeder.
2. **`find_by_genre(movies, genre)`:** `filter()` ve `lambda` kullanarak verilen türe sahip filmleri döndürür.
3. **`find_by_max_price(movies, max_price)`:** `filter()` ile `max_price` altında seansı olan filmleri bulur.
4. **`start_order(order, customer_name, customers)`:** Yeni sipariş başlatır ve müşteri kaydı yoksa `customers` sözlüğünde oluşturur.
5. **`select_tickets(movies, order, movie_title, showtime_idx, qty)`:** Film/seans varlığını ve `seats` yeterliliğini kontrol eder; yetersizse uyarı döndürür.
6. **`add_snack(snack_menu, order, item_name, qty)`:** Menüde ürün varsa `(item_name, qty, price)` şeklinde `tuple` olarak siparişe ekler.
7. **`calculate_subtotal(order)`:** Bilet tutarı ile snack kalemlerini (`map()` ve `reduce()` kullanarak) toplayıp ara toplamı hesaplar.
8. **`apply_fees_recursive(amount, rates, index=0)`:** Özyinelemeli (`recursive`) fonksiyondur; `rates = (0.05, 0.02, 0.01)` demetindeki her oranı sırayla `amount * (1 + rate)` şeklinde uygulayıp sonraki adıma aktarır.
9. **`finalize_booking(movies, order, customers, final_total, subtotal)`:** Seçili film/seans varsa kalan koltuğu azaltır, satılan bilet sayısını artırır, siparişi müşteri geçmişine ekler ve aktif siparişi sıfırlar.
10. **`format_receipt(order_record, subtotal, total_with_fees)`:** Hizalı kolonlarla fiş metnini üretir.
11. **`get_customer_history(customers, customer_name)`:** Müşteri varsa geçmiş siparişlerini listeler, yoksa anlaşılır mesaj verir.
12. **`get_popularity_report(movies)`:** Filmleri toplam satılan bilete göre çoktan aza sıralayıp rapor üretir.

*(İsteğe bağlı olarak konsol giriş-çıkış menüsünü yöneten `main()` fonksiyonunu da en alta koyabilirsin.)*

---

### 3. Kritik Noktalarda Kısa Örnekler

**Özyinelemeli Ücret Hesabı (`recursive`):**

```python
FEE_RATES = (0.05, 0.02, 0.01)

def apply_fees_recursive(amount, rates=FEE_RATES, idx=0):
    if idx == len(rates):
        return amount
    updated = amount * (1 + rates[idx])
    return apply_fees_recursive(updated, rates, idx + 1)

```

**`map()`, `filter()` ve `reduce()` Kullanımı:**

```python
from functools import reduce

# Snack kalemleri: [("Cola", 2, 3.5), ...] -> her kalemin tutarı map ile, toplamı reduce ile
snack_totals = list(map(lambda item: item[1] * item[2], order["snacks"]))
snack_sum = reduce(lambda acc, val: acc + val, snack_totals, 0.0)

# Belirli türdeki filmleri filter ile süzme
matching_titles = list(
    filter(lambda title: target_genre.lower() in {g.lower() for g in movies[title]["genres"]}, movies.keys())
)

```

**1. Adım: Temel Veri Yapılarını Kurmak** 

Kod yazmaya başlarken önce tüm verilerin program çalışırken hafızada nerede duracağını tanımlamalıyız. Dosya kaydı olmadığı için her şey Python içindeki veri yapılarında tutulacak.

İlk olarak şu dört yapıyı kurarak başla:

movies (dict — Sözlük): Film adını anahtar (key) yapıp içine filmin türlerini (set — küme, tekrar etmesin diye) ve seanslarını (list — liste) koyacağız.

snack_menu (dict — Sözlük): İkram ürünlerini ve fiyatlarını tutacak.

customers (dict — Sözlük): Müşteri adlarına karşılık geçmiş sipariş listelerini tutacak.

current_order (dict — Sözlük): O an işlem yapılan müşterinin sepetini tutacak; içinde ikram kalemleri tuple olarak duracak.

** Bu yapıyı kurduğunda neden film türlerinde set, seanslarda list ve sipariş kalemlerinde tuple seçtiğimizi aklında tut.**


***2. Adım: Film Ekleme ve Arama Fonksiyonları**

Veri yapılarını kurduğumuza göre artık ilk fonksiyonlarımızı yazmaya başlayabiliriz. Her fonksiyonun tek bir işi olacak:

add_movie(movies, title, genres, showtimes): Yeni film ekler. Türleri set içine çevirerek aynı türün iki kez eklenmesini engeller.

find_by_genre(movies, genre): Verilen türe sahip filmleri filter() ve lambda kullanarak bulur.

find_by_max_price(movies, max_price): Verilen fiyatın altında veya eşit seansı olan filmleri filter() ve lambda kullanarak bulur.

1. add_movie(movies, title, genres, showtimes)
Bu fonksiyon, movies sözlüğüne yeni bir film ekler veya aynı title varsa üzerine yazar.

movies[title] = ...: Film adını (title) anahtar (key) olarak kullanır ve değer (value) olarak içinde iki bilgi tutan bir sözlük atar.

"genres": set(genres): Türler listesini set(...) (küme) içine alır. Böylece aynı tür birden fazla kez yazılsa bile (örneğin ["Action", "Action"]) tekrarı engeller.

"showtimes": showtimes: Seans bilgilerini doğrudan saklar (örneğin [{"time": "18:00", "price": 12.0}, ...]).

2. find_by_genre(movies, genre)
Verilen türe (genre) uyan film adlarının listesini döndürür.

target = genre.strip().lower(): Kullanıcının girdiği aranan türü alır; baştaki/sondaki boşlukları .strip() ile siler ve .lower() ile küçük harfe çevirir (örneğin "  Sci-Fi " -> "sci-fi").

movies.keys(): Sözlükteki tüm film adlarını (başlıkları) sırayla gezer.

lambda title: ...: Her bir film başlığı (title) için koşulun True mu False mu olduğunu kontrol eden kısa anonim fonksiyondur.

{g.lower() for g in movies[title]["genres"]}: O filmin türlerini tek tek küçük harfe çevirip geçici bir küme oluşturur. Böylece "Action" ile "action" eşleşir.

target in ...: Aranan tür bu küçük harfli kümede var mı diye bakar.

filter(..., movies.keys()): Koşulu sağlayan film başlıklarını seçer.

list(matches): filter nesnesini normal bir Python listesine çevirir. Eşleşme yoksa [] (boş liste) döner.

3. find_by_max_price(movies, max_price)
Bilet fiyatı max_price değerine eşit veya ondan daha ucuz olan en az bir seansa sahip filmleri bulur.

movies[title]["showtimes"]: İlgili filmin seans listesini alır.

st["price"] <= max_price: Her bir seans (st) için fiyatın bütçe sınırında (max_price veya altında) olup olmadığını kontrol eder.

any(...): Seanslar içinde en az biri bu fiyat koşulunu sağlıyorsa True, hiçbiri sağlamıyorsa False döndürür.

filter(...) ve list(matches): Koşulu sağlayan film adlarını filtreleyip liste halinde döndürür.


***Dikkat Etmen Gerekenler***
set(genres) sayesinde türler küme olarak tutulur ve tekrar etmez.

find_by_genre içinde büyük/küçük harf farkından dolayı arama kaçmasın diye .lower() kullanıyoruz.

Eşleşme yoksa boş liste [] döner; böylece olmayan bir tür arandığında program hata verip çökmez.

******************
**3. ADIM** 
3. Adım: Sipariş Başlatma ve Bilet Seçme Fonksiyonları

Artık film ekleme ve arama hazır olduğuna göre müşteri akışına geçebiliriz. Bu adımda iki küçük, tek sorumluluklu fonksiyon yazacağız:

start_order(order, customer_name, customers): Yeni bir siparişi sıfırdan başlatır (customer adını yazar, movie ve showtime_idx değerlerini None yapar, tickets sayısını 0 ve snacks listesini boş [] yapar). Müşteri customers sözlüğünde yoksa boş bir geçmiş listesiyle ([]) kaydeder.

select_tickets(movies, order, movie_title, showtime_idx, qty): Seçilen filmin, seans indeksinin ve bilet adedinin geçerli olup olmadığını kontrol eder. Programın çökmemesi için şu kontrolleri yapmalıyız:

Film movies içinde yoksa veya qty sıfırdan küçük/eşitse hata mesajı döndürür.

showtime_idx seans listesinin sınırları dışındaysa hata mesajı döndürür.

İstenen qty, o seanstaki kalan seats sayısından fazlaysa rezervasyonu reddedip uyarı döndürür.

Her şey uygunsa order["movie"], order["showtime_idx"] ve order["tickets"] değerlerini günceller.

(Not: Kalan koltuğu düşürme ve sold sayısını artırma işini ödeme/kapatma adımına bırakıyoruz; böylece müşteri sepetten vazgeçerse koltuklar boşa kilitlenmez.)

Bu iki fonksiyon, sinema otomasyonunda yeni bir sipariş başlatma ve film/seans/bilet seçimi adımlarını doğrulayarak yönetir. İkisi de (başarılı_mı, mesaj) şeklinde iki elemanlı bir tuple (bool, str) döndürür.

1. start_order(order, customer_name, customers)
Müşteri için temiz bir sipariş taslağı oluşturur ve müşteri kaydı yoksa ekler.

clean_name = customer_name.strip(): Adın başındaki ve sonundaki gereksiz boşlukları temizler.

if not clean_name:: Boş veya sadece boşluklardan oluşan bir ad girilirse işlemi durdurur ve False ile hata mesajı döndürür.

if clean_name not in customers:: Müşteri daha önce kaydedilmemişse customers sözlüğüne boş bir geçmiş listesi ([]) ile ekler.

order[...] = ...: Önceki siparişten kalabilecek eski seçimleri sıfırlar; movie ve showtime_idx değerlerini None, tickets değerini 0, snacks değerini [] yapar.

2. select_tickets(movies, order, movie_title, showtime_idx, qty)

Aktif bir siparişe film, seans indeksi (idx) ve bilet adedi eklemeden önce tüm koşulları kontrol eder.

Müşteri kontrolü (order.get("customer") is None): start_order çağrılmadan bilet seçilmesini engeller.

• order.get("customer") ne yapar?: Sipariş bilgilerini tutan sözlük (dictionary) yapısının içinde "customer" (müşteri) bilgisinin olup olmadığına bakar. Eğer henüz bir müşteri atanmamışsa hata vermek yerine None (boş/yok) değerini döndürür.
• is None kontrolü ne işe yarar?: Müşteri bilgisinin gerçekten boş olup olmadığını doğrular. Eğer boşsa, start_order (siparişi başlat) fonksiyonunun henüz çalıştırılmadığı anlaşılır.
• Neden engellenir?: Kimin adına kesileceği belli olmayan bir biletin sepete eklenmesi veri tutarsızlığına ve sistem hatalarına yol açar. Bu kontrol sayesinde sistem önce siparişi başlatmaya zorlar, ardından bilet seçimine izin verir.


Film kontrolü (movie_title not in movies): Film adı movies sözlüğünde yoksa False döndürür.

Seans indeksi kontrolü (isinstance(showtime_idx, int) ve aralık): showtime_idx tam sayı olmalı ve 0 ile len(showtimes) - 1 aralığında olmalıdır (örneğin 2 seans varsa geçerli indeksler 0 ve 1'dir).

Python'daki isinstance() fonksiyonu, bir değişkenin veya değerin belirli bir veri tipine (veya sınıfına) ait olup olmadığını kontrol eden yerleşik bir fonksiyondur. Sonuç olarak her zaman True (doğru) veya False (yanlış) döndürür.
• Veri Tipi Kontrolü (isinstance(showtime_idx, int)): Girilen showtime_idx (seans indeksi) değerinin bir tam sayı (int) olup olmadığına bakar. Kullanıcı sayı yerine yanlışlıkla "1", "sabah" gibi bir metin veya ondalıklı bir sayı girerse sistem işlemi reddeder.

Bilet adedi kontrolü (isinstance(qty, int) ve qty <= 0): Bilet sayısının pozitif bir tam sayı (1 veya daha fazla) olduğunu doğrular.

Koltuk kapasitesi kontrolü (qty > available_seats): İstenen bilet sayısı, o seanstaki boş koltuk sayısından (seats) fazlaysa işlemi reddeder.

Siparişi güncelleme: Tüm kontroller geçerse seçilen movie_title, showtime_idx ve qty değerlerini order sözlüğüne yazar ve onay mesajı döndürür.

Küçük Bir Dikkat Noktası
select_tickets şu an yalnızca kalan koltuk sayısını kontrol ediyor; sipariş tamamlandığında showtimes[showtime_idx]["seats"] değerini qty kadar düşüren ayrı bir tamamlama/ödeme fonksiyonun olması gerekir.

isinstance(True, int) Python'da True döndürür; kullanıcıdan gelen verilerde bool ihtimali varsa type(x) is int kontrolü daha katı bir güvenlik sağlar.


