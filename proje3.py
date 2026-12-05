# Proje 3: Kelime Analiz Aracı (Word Analysis Tool)

# 1. Kullanıcıdan bir cümle alma
sentence = input("Lütfen bir cümle girin: ")

# 2. Karakter sayısı (boşluklar hariç)
# replace(" ", "") ile boşlukları yok sayıp karakterleri sayıyoruz
char_count = len(sentence.replace(" ", ""))

# 3. Kelime sayısı
# split() metodu cümleyi boşluklardan bölerek kelimelerden oluşan bir liste üretir
words = sentence.split()
word_count = len(words)

# 4. Benzersiz kelimeler (set kullanarak)
# Set yapıları aynı elemandan birden fazla olmasını engeller
unique_words = set(w.lower() for w in words)

# 5. En uzun kelimeyi bulma
longest_word = ""
if words:
    # max() fonksiyonu uzunluğa (key=len) göre en uzun kelimeyi seçer
    longest_word = max(words, key=len)

# Sonuçları ekrana yazdırma
print("\n--- Cümle Analiz Sonuçları ---")
print(f"Karakter sayısı (boşluksuz): {char_count}")
print(f"Kelime sayısı: {word_count}")
print(f"Benzersiz kelimeler: {unique_words}")
print(f"En uzun kelime: {longest_word}")