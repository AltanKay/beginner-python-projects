def yasHesapla(dogumYili):
    return 2023 - dogumYili

def EmekliligeKacYilKaldi(dogumYili, isim):
    yas = yasHesapla(dogumYili)
    emeklilik = 65 - yas
    if emeklilik > 0:
        print(f'{isim} emekliliğinize {emeklilik} yıl kaldı')
    else:
        print(f'{isim} Zaten emekli oldunuz')

EmekliligeKacYilKaldi(int(input('dogum yili giriniz:' )), input('isim girin'))
