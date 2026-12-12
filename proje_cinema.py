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
add_movie(
    movies,
    "Starlight Odyssey",
    ["Sci-Fi", "Adventure", "Sci-Fi"],  # "Sci-Fi" tekrarlı verildi; set bunu teke indirecek
    [{"time": "20:00", "price": 9.00, "seats": 45, "sold": 0}],
)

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

# 4.ADIM

from functools import reduce


def add_snack(snack_menu, order, item_name, qty):
    if order.get("customer") is None:
        return False, "Önce bir müşteri ile sipariş başlatmalısınız."

    if item_name not in snack_menu:
        return False, f"'{item_name}' snack menüsünde bulunamadı."

    if not isinstance(qty, int) or qty <= 0:
        return False, "Ürün adedi en az 1 olmalıdır."

    unit_price = snack_menu[item_name]
    snack_item = (item_name, qty, unit_price)
    order["snacks"].append(snack_item)
    return True, f"{item_name} x{qty} siparişe eklendi."


def calculate_subtotal(movies, order):
    ticket_total = 0.0
    if order.get("movie") in movies and order.get("showtime_idx") is not None:
        showtime = movies[order["movie"]]["showtimes"][order["showtime_idx"]]
        ticket_total = order["tickets"] * showtime["price"]

    snack_amounts = map(lambda item: item[1] * item[2], order["snacks"])
    snack_total = reduce(lambda acc, val: acc + val, snack_amounts, 0.0)

    return round(ticket_total + snack_total, 2)

# print(add_snack(snack_menu, current_order, "Popcorn (Large)", 1))
# print(add_snack(snack_menu, current_order, "Cola", 2))
# print(add_snack(snack_menu, current_order, "Pizza", 1))  # Menüde olmayan ürün testi
# print("Ara toplam (Subtotal):", calculate_subtotal(movies, current_order))

FEE_RATES = (0.05, 0.02, 0.01)


def apply_fees_recursive(amount, rates=FEE_RATES, idx=0):
    if idx == len(rates):
        return round(amount, 2)

    updated_amount = amount * (1 + rates[idx])
    return apply_fees_recursive(updated_amount, rates, idx + 1)

#deneme icin:

# sub = calculate_subtotal(movies, current_order)
# with_fees = apply_fees_recursive(sub)
# print("Ara toplam:", sub, "| Ücretli toplam:", with_fees)

#6. Adım: Ödeme Kapatma ve Fiş Yazdırma Fonksiyonları

def finalize_booking(movies, order, customers):
    customer_name = order.get("customer")
    movie_title = order.get("movie")
    showtime_idx = order.get("showtime_idx")
    tickets = order.get("tickets", 0)

    if not customer_name or customer_name not in customers:
        return False, "Aktif bir müşteri siparişi bulunamadı."

    if not movie_title or movie_title not in movies or showtime_idx is None:
        return False, "Ödeme yapabilmek için önce bir film ve seans seçmelisiniz."

    showtime = movies[movie_title]["showtimes"][showtime_idx]
    if tickets > showtime["seats"]:
        return False, "Yetersiz koltuk nedeniyle ödeme tamamlanamadı."

    showtime["seats"] -= tickets
    showtime["sold"] += tickets

    subtotal = calculate_subtotal(movies, order)
    total_with_fees = apply_fees_recursive(subtotal)

    receipt_record = {
        "customer": customer_name,
        "movie": movie_title,
        "showtime": showtime["time"],
        "tickets": tickets,
        "ticket_price": showtime["price"],
        "snacks": list(order["snacks"]),
        "subtotal": subtotal,
        "total_with_fees": total_with_fees,
    }

    customers[customer_name].append(receipt_record)

    order["movie"] = None
    order["showtime_idx"] = None
    order["tickets"] = 0
    order["snacks"] = []

    return True, receipt_record


def format_receipt(record):
    lines = [
        "========== RECEIPT ==========",
        f"Customer: {record['customer']}",
        f"Movie:    {record['movie']} ({record['showtime']})",
        "------------------------------",
    ]

    if record["tickets"] > 0:
        ticket_line_total = record["tickets"] * record["ticket_price"]
        label = f"Tickets ({record['tickets']} x ${record['ticket_price']:.2f})"
        lines.append(f"{label:<22} ${ticket_line_total:>6.2f}")

    for item_name, qty, unit_price in record["snacks"]:
        item_total = qty * unit_price
        label = f"{item_name} x{qty}"
        lines.append(f"{label:<22} ${item_total:>6.2f}")

    lines.extend([
        "------------------------------",
        f"{'Subtotal:':<22} ${record['subtotal']:>6.2f}",
        f"{'Total with fees:':<22} ${record['total_with_fees']:>6.2f}",
        "==============================",
    ])
    return "\n".join(lines)

#test icin:

# ok, result = finalize_booking(movies, current_order, customers)
# if ok:
#     print(format_receipt(result))
# else:
#     print("Uyarı:", result)

# # Film seçilmeden tekrar ödeme denemesi (hata yakalama testi)
# ok_empty, msg_empty = finalize_booking(movies, current_order, customers)
# print("Boş sipariş testi:", ok_empty, "-", msg_empty)

#7. ADIM 

def get_customer_history(customers, customer_name):
    clean_name = customer_name.strip()
    if clean_name not in customers:
        return f"'{clean_name}' adlı müşteri sistemde bulunamadı."

    history = customers[clean_name]
    if not history:
        return f"{clean_name} için henüz kayıtlı geçmiş sipariş yok."

    lines = [f"=== {clean_name} - Sipariş Geçmişi ==="]
    for idx, rec in enumerate(history, start=1):
        lines.append(
            f"{idx}. {rec['movie']} ({rec['showtime']}) - "
            f"{rec['tickets']} bilet, {len(rec['snacks'])} ikram kalemi, "
            f"Toplam: ${rec['total_with_fees']:.2f}"
        )
    return "\n".join(lines)


def get_popularity_report(movies):
    if not movies:
        return "Sistemde kayıtlı film bulunmuyor."

    rankings = []
    for title, info in movies.items():
        total_sold = sum(st.get("sold", 0) for st in info["showtimes"])
        rankings.append((title, total_sold))

    rankings.sort(key=lambda pair: pair[1], reverse=True)

    lines = ["=== Popülerlik Raporu (Satılan Bilet) ==="]
    for rank, (title, sold_count) in enumerate(rankings, start=1):
        lines.append(f"{rank}. {title:<22} {sold_count} bilet")
    return "\n".join(lines)

# print(get_customer_history(customers, "Ahmet Yılmaz"))
# print(get_customer_history(customers, "Bilinmeyen Kişi"))
# print(get_popularity_report(movies))

# --- Son Kontrol Bloğu (Teslim öncesi silinebilir / yoruma alınabilir) ---
start_order(current_order, "Zeynep Kaya", customers)
select_tickets(movies, current_order, "Midnight Laughs", 0, 2)
add_snack(snack_menu, current_order, "Nachos", 1)

ok, rec = finalize_booking(movies, current_order, customers)
if ok:
    print(format_receipt(rec))

print(get_popularity_report(movies))