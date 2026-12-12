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