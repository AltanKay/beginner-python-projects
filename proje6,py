# Proje 6: Mini Kütüphane Yönetim Sistemi (Mini Library Management System)

# Başlangıç kütüphane sözlüğü ve ödünç alınanlar kümesi
library = {
    "python101": "Available",
    "datascience": "Available",
    "algorithms": "Available"
}

borrowed_books = set()

# Sonsuz döngü ile kullanıcı çıkış yapana kadar menünün çalışmasını sağlıyoruz
while True:
    print("\n--- Kütüphane Menüsü ---")
    print("1 - Kitap Ekle")
    print("2 - Kitap Ödünç Al")
    print("3 - Kitap İade Et")
    print("4 - Tüm Kitapları Görüntüle ve İstatistikler")
    print("5 - Çıkış")
    
    choice = input("Seçiminiz (1-5): ").strip()
    
    if choice == "1":
        # Kitap ekleme
        book = input("Eklenecek kitabın adı: ").strip().lower()
        if book in library:
            print(f"-> Uyarı: '{book}' zaten kütüphanede mevcut!")
        else:
            library[book] = "Available"
            print(f"-> Başarılı: '{book}' kütüphaneye eklendi.")
            
    elif choice == "2":
        # Kitap ödünç alma
        book = input("Ödünç almak istediğiniz kitabın adı: ").strip().lower()
        if book in library:
            if library[book] == "Available":
                library[book] = "Borrowed"
                borrowed_books.add(book)
                print(f"-> Başarılı: '{book}' ödünç alındı.")
            else:
                print(f"-> Üzgünüz, '{book}' şu an başka birisinde (Borrowed)!")
        else:
            print(f"-> Uyarı: '{book}' kütüphanede bulunmuyor!")
            
    elif choice == "3":
        # Kitap iade etme
        book = input("İade etmek istediğiniz kitabın adı: ").strip().lower()
        if book in library:
            if library[book] == "Borrowed":
                library[book] = "Available"
                borrowed_books.discard(book)  # Küstelen/Set'ten güvenli silme
                print(f"-> Başarılı: '{book}' iade edildi.")
            else:
                print(f"-> Bilgi: '{book}' zaten rafta (Available) görünmüyor mu?")
        else:
            print(f"-> Uyarı: '{book}' bu kütüphaneye ait bir kitap değil!")
            
    elif choice == "4":
        # Kitapları ve istatistikleri listeleme
        print("\n--- Kütüphane Envanteri ve İstatistikler ---")
        total_books = len(library)
        borrowed_count = len(borrowed_books)
        available_count = total_books - borrowed_count
        
        for book, status in library.items():
            print(f"- {book.title()}: {status}")
            
        print(f"\n📊 İstatistikler:")
        print(f"Toplam Kitap Sayısı: {total_books}")
        print(f"Raftakiler (Available): {available_count}")
        print(f"Ödünç Verilenler (Borrowed): {borrowed_count}")
        print(f"Ödünç Alınan Kitaplar Seti: {borrowed_books}")
        
    elif choice == "5":
        print("Kütüphane sisteminden çıkılıyor. İyi günler!")
        break
    else:
        print("Geçersiz seçim! Lütfen 1 ile 5 arasında bir sayı girin.")