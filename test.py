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

# target_number = 42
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

# sozluk= dict(ali='34',veli='46')
# print(sozluk)

# Kullanıcıdan yan yana boşluklu sayılar aldığımızı düşünelim: "3 5 8 10"
# input().split() -> ['3', '5', '8', '10'] listesini oluşturur.
# map(int, ...) -> Bu listedeki her bir string elemanı tek tek int() fonksiyonuna sokarak sayıya çevirir.

# sayilar = list(map(int, input("Sayıları boşluk bırakarak girin: ").split()))

# print(sayilar)
# print(type(sayilar[0]))  # Çıktısı <class 'int'> olur

# elma=3
# muz=5

# if elma>muz:
#  print("elma muzdan pahalidir")
# else:
#  print("elma muzdan pahali degildir")

# x= int(input("bir sayi giriniz:"))
# if x>0:
#    print("pozitif")

# soz = input('bir kelime yaziniz:')

# for i in soz: 
#  print(i) 
 
# soz = input('bir kelime yaziniz:')
# i=0
# while i< len(soz):
#  print(soz[i])
#  i+=1


# for i in range(1,100):
#   if i % 4==0 or i % 3==0:
#    print(i)

# number =7
# deneme_sayisi= 0
# while True:
#     tahmin = int(input('Bir sayi tahmin ediniz:'))
#     if tahmin==number:
#         print('tebrikler')
#         break
#     else:
#         print('tekrar deneyiniz')
#     deneme_sayisi+=1
# print("deneme_sayisi:" , deneme_sayisi)
  

# students=['Ali', "Ayse", 'Mehmet']
# ages =[14, 15,14]
# for i in range(len(students)):
#     print(students[i], '-', ages[i], 'yasinda')

# sayi = range(1,20)
# liste=[]
# for i in sayi:
#     if i%2==0:
#        sayi2=i**2
#        liste.append(sayi2)
# # print(liste)
# isimler = ['Ali', "Zeynep", 'Ali', 'Fatma']
# kume= set(isimler)
# print(kume)

# print(type(kume))

# x= input('bir kelime yaziniz;')
# y= x.split()
# kelime_sayisi= len(y)
# karakter_sayisi= x.replace(" ", "")
# z= set(x)
# print(len(karakter_sayisi))
# print(kelime_sayisi)
# print(z)

# x= input('bir kelime yaziniz;')
# y= x.split()
# kelime_sayisi= len(y)
# print(kelime_sayisi)

# x= input('bir kelime yaziniz;')
# print(len(x.split()))

# sinif= {'ali': "14", 'ahmet':'15', 'ayse': '13'}
# print(sinif)
# user= input('bir isim giriniz: ')
# yas= input('yasini giriniz; ')
# sinif[user]=yas
# print(sinif)

# names=[]
# ages=[]
# sinif={}
# sinif={'name':['ali'], 'age':[12]}
# sinif['name']='ali'
# sinif['age']=12
# user= input('bir isim giriniz: ')
# yas= input('yasini giriniz; ')
# ages.append(yas)
# names.append(user)

# print("İsimler Kutusu:", names)
# print("Yaşlar Kutusu:", ages)

# 'gokce gun'.split()
numbers= [1,2,3,4,5]
result= list(map(lambda number: number%2==0, numbers))
print(result)