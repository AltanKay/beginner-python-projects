# Proje 4: Mini Market Sepeti (Mini Market Basket)

# Ürünler ve fiyatları (Sözlük / Dictionary yapısı)
products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}

basket = []
total_price = 0

print("Marketimize hoş geldiniz! Mevcut ürünler: apple, banana, bread, milk")

# Kullanıcıdan 3 ürün istemek için döngü
for i in range(3):
    item = input(f"{i+1}. almak istediğiniz ürünü girin: ").strip().lower()
    
    # Ürün sözlükte var mı kontrol ediyoruz
    if item in products:
        basket.append(item)
        total_price += products[item]
        print(f"-> '{item}' sepete eklendi.")
    else:
        print(f"-> Uyarı: '{item}' marketimizde bulunmuyor!")

# Sonuçları istenen formatta ekrana yazdırma
print("\n--- Alışveriş Özeti ---")
if basket:
    # ', '.join() listeyi aralarına virgül koyarak metne çevirir
    print(f"Your basket: {', '.join(basket)}")
    print(f"Total price: {total_price} TL")
else:
    print("Sepetiniz boş kaldı.")