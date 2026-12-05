# Proje 5: Öğrenci Not Sistemi (Student Grading System)

students = {}

print("Lütfen 3 öğrenci ve her biri için 3'er not giriniz:")

# 3 öğrenci almak için döngü
for i in range(3):
    name = input(f"\n{i+1}. öğrencinin adını girin: ")
    
    grades = []
    # Her öğrenci için 3 not alma döngüsü
    for j in range(3):
        grade = float(input(f"-> {name} adlı öğrencinin {j+1}. notunu girin: "))
        grades.append(grade)
        
    # Sözlüğe öğrenci adını key, notlar listesini value olarak ekleme
    students[name] = grades

print("\n--- Öğrenci Not Ortalamaları ---")
highest_avg = -1
top_student = ""

# Sözlükteki verileri işleme (.items() ile hem anahtarı hem değeri alırız)
for name, grades in students.items():
    # sum(): listedeki sayıların toplamı, len(): listedeki eleman sayısı
    average = sum(grades) / len(grades)
    print(f"{name}: Ortalama = {average:.2f}")
    
    # En yüksek ortalamaya sahip öğrenciyi bulma (Extra)
    if average > highest_avg:
        highest_avg = average
        top_student = name

print(f"\n🏆 En yüksek ortalamaya sahip öğrenci: {top_student} (Ortalama: {highest_avg:.2f})")