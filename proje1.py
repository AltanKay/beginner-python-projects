# Proje 1: Favori Film Listesi

# 1. Kullanıcıdan 3 favori film isteyelim ve bir liste oluşturalım
movies = []

# Döngü kullanarak kullanıcıdan sırayla 3 film alalım
for i in range(1, 4):
    movie = input(f"{i}. favori filminizi girin: ")
    movies.append(movie)

print("\n--- Film Listeniz ---")

# 2. Tam listeyi yazdır
print("Full list:", movies)

# 3. İlk filmi yazdır (Python'da listeler 0. indexten başlar)
print("First movie:", movies[0])

# 4. Son filmi yazdır (-1 sondan ilk elemanı verir)
print("Last movie:", movies[-1])

# 5. Film sayısını yazdır (len() fonksiyonu ile)
print("Number of movies:", len(movies))