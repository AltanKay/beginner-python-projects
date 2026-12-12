movies = {
    "Galaxy Quest 2": {
        "genres": {"Sci-Fi", "Comedy"},
        "showtimes": [
            {"time": "19:30", "price": 10.00, "seats": 40, "sold": 0},
            {"time": "22:00", "price": 12.00, "seats": 30, "sold": 0},
        ],
    },
    "Midnight Laughs": {
        "genres": {"Comedy"},
        "showtimes": [
            {"time": "17:00", "price": 8.00, "seats": 25, "sold": 0},
            {"time": "20:15", "price": 9.50, "seats": 35, "sold": 0},
        ],
    },
    "Shadow Protocol": {
        "genres": {"Action", "Thriller"},
        "showtimes": [
            {"time": "18:00", "price": 11.00, "seats": 50, "sold": 0},
            {"time": "21:30", "price": 13.00, "seats": 20, "sold": 0},
        ],
    },
}

snack_menu = {
    "Popcorn (Large)": 6.00,
    "Cola": 3.50,
    "Nachos": 5.50,
}

customers = {}

current_order = {
    "customer": None,
    "movie": None,
    "showtime_idx": None,
    "tickets": 0,
    "snacks": [],
}




def add_movie(movies, title, genres, showtimes):
    movies[title] = {
        "genres": set(genres),
        "showtimes": showtimes,
    }


def find_by_genre(movies, genre):
    target = genre.strip().lower()
    matches = filter(
        lambda title: target in {g.lower() for g in movies[title]["genres"]},
        movies.keys(),
    )
    return list(matches)


def find_by_max_price(movies, max_price):
    matches = filter(
        lambda title: any(st["price"] <= max_price for st in movies[title]["showtimes"]),
        movies.keys(),
    )
    return list(matches)

# ARA KONTROL
# print("Tüm veriler:", movies)
# print("Sci-Fi araması:", find_by_genre(movies, "  sci-fi "))
# print("Olmayan tür araması:", find_by_genre(movies, "Horror"))
# print("12.0 ve altı fiyat:", find_by_max_price(movies, 12.0))
# print("8.0 ve altı fiyat:", find_by_max_price(movies, 8.0))

# --- Geçici Test Alanı ---
# add_movie(
#     movies,
#     "Starlight Odyssey",
#     ["Sci-Fi", "Adventure", "Sci-Fi"],  # "Sci-Fi" tekrarlı verildi; set bunu teke indirecek
#     [{"time": "20:00", "price": 9.00, "seats": 45, "sold": 0}],
# )

# print("Eklenen filmin türleri (set):", movies["Starlight Odyssey"]["genres"])
# print("Comedy filmleri:", find_by_genre(movies, "comedy"))
# print("Olmayan tür (Horror):", find_by_genre(movies, "Horror"))
# print("9.00 ve altı fiyatlı filmler:", find_by_max_price(movies, 9.00))

def start_order(order, customer_name, customers):
    clean_name = customer_name.strip()
    if not clean_name:
        return False, "Müşteri adı boş olamaz."

    if clean_name not in customers:
        customers[clean_name] = []

    order["customer"] = clean_name
    order["movie"] = None
    order["showtime_idx"] = None
    order["tickets"] = 0
    order["snacks"] = []
    return True, f"{clean_name} için yeni sipariş başlatıldı."


def select_tickets(movies, order, movie_title, showtime_idx, qty):
    if order.get("customer") is None:
        return False, "Önce bir müşteri ile sipariş başlatmalısınız."

    if movie_title not in movies:
        return False, f"'{movie_title}' adlı film sistemde bulunamadı."

    showtimes = movies[movie_title]["showtimes"]
    if not isinstance(showtime_idx, int) or showtime_idx < 0 or showtime_idx >= len(showtimes):
        return False, "Geçersiz seans seçimi."

    if not isinstance(qty, int) or qty <= 0:
        return False, "Bilet adedi en az 1 olmalıdır."

    available_seats = showtimes[showtime_idx]["seats"]
    if qty > available_seats:
        return False, f"Yeterli koltuk yok. Kalan koltuk: {available_seats}"

    order["movie"] = movie_title
    order["showtime_idx"] = showtime_idx
    order["tickets"] = qty
    return True, f"{movie_title} ({showtimes[showtime_idx]['time']}) için {qty} bilet seçildi."

# TEST
# print(start_order(current_order, "Ahmet Yılmaz", customers))
# print(select_tickets(movies, current_order, "Galaxy Quest 2", 0, 2))
# print(select_tickets(movies, current_order, "Galaxy Quest 2", 0, 41))  # Yetersiz koltuk testi
# print("Müşteriler:", customers)
# print("Aktif sipariş:", current_order)


