# Proje 2: Yaş Kontrolü (Age Check)

# 1. Kullanıcıdan yaşını sorma ve sayıya (integer) çevirme
age_input = input("Yaşınız kaç? ")
age = int(age_input)

# Koşul ifadeleri ile yaş kontrolü
if age < 18:
    print("You are not an adult")
else:
    print("You are an adult")

# 2. Doğum yılını sorma ve 2025 yılına göre yaşı hesaplama
birth_year_input = input("Hangi yılda doğdunuz? ")
birth_year = int(birth_year_input)

current_year = 2025
calculated_age = current_year - birth_year

print(f"{current_year} yılına göre yaşınız: {calculated_age}")