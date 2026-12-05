#python baslangic

# if 1+2==3:

#  print("bu dogru bir toplama islemi")

#ders 2
# Ctrl K ve Ctrl C tuslari ile coklu yorum diyez  atar
# aaa
# bbb
# ccc

#ders 4 variable
# x=9 
# print(x+1)

# print(7>4)
# print('yazilim' + str(3))
# kullanici_girdisi = input("Lütfen bir metin girin: ")
# print("Girdiğiniz
#not2=int(input("1.notunuzu giriniz:"))
# print(str("222"))
# yas = 25
# ehliyet_var = True

# print(yas >= 18 and ehliyet_var)   # True
# print(yas >= 30 and ehliyet_var)   # False         ............01.12.2026

# cizgi = "-" * 10
# print(cizgi)    # ----------

# kelime = "Merhaba " * 3
# print(kelime)   # Merhaba Merhaba Merhaba
# for i in range(5):
#     user_input = input("Döngüden çıkmak için 'q' tuşuna basın: ")
#     if user_input == 'q':
#         break
#     print(f"{i} işlem tamamlandı.")

target_number = 42

# while True:
#     guess = int(input("Tahmininizi girin: "))
#     if guess == target_number:
#         print("Tebrikler, doğru tahmin!")
#         break
#     else:
#         print("Yanlış tahmin, tekrar deneyin.")

#LIST COMPREHENSIONS

# expression: Oluşturulacak yeni elemanın ifadesi.
# item: Iterable (örneğin liste, dizi veya range) içindeki her bir öğe.
# iterable: Üzerinde döngü yapılacak olan veri yapısı.
# condition (isteğe bağlı): Bir koşula bağlı olarak elemanları filtrelemek için kullanılır.
# Örnek 1: Kareler Listesi

# numbers = [1, 2, 3, 4, 5]
# squared_numbers = [x ** 2 for x in numbers]
# print(squared_numbers)
# # squared_numbers: [1, 4, 9, 16, 25]

# liste= ['a','s']
# liste.pop()
# set(liste)
# print(liste)
# copy(liste)

# print('a' in liste)
# my_set = {10, 5, 25, 30}
# max_element = max(my_set)
# print(my_set)

sozluk= dict(ali='34',veli='46')
print(sozluk)