import sqlite3

# Veri tabanı dosyasının adı
DATABASE = "tutorial.db"

def create_tables():
    """Veri tabanı tablolarını oluşturur."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        # movie tablosunu oluştur
        cur.execute("CREATE TABLE IF NOT EXISTS movie(movie_id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, year INTEGER, score REAL)")

        # favorites tablosunu oluştur
        cur.execute("""
            CREATE TABLE IF NOT EXISTS favorites (
                favorite_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                movie_id INTEGER,
                FOREIGN KEY (movie_id) REFERENCES movie(movie_id)
            )
        """)
        conn.commit()
        print("Tablolar başarıyla oluşturuldu.")
    except Exception as e:
        print(f"Tablo oluşturulurken hata oluştu: {e}")
    finally:
        conn.close()

def insert_movie_data():
    """Örnek anime verilerini movie tablosuna ekler."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        cur.executemany("""
            INSERT OR IGNORE INTO movie (name, year, score) VALUES (?, ?, ?)
        """, [
            ('Naruto', 2002, 8.3),
            ('One Piece', 1999, 8.6),
            ('Cowboy Bebop', 1998, 8.9),
            ('Neon Genesis Evangelion', 1995, 8.6),
            ('Death Note', 2006, 8.6),
            ('Fullmetal Alchemist: Brotherhood', 2009, 9.1),
            ('Attack on Titan', 2013, 9.0),
            ('Steins;Gate', 2011, 8.8),
            ('Spirited Away', 2001, 8.6),
            ('Your Name', 2016, 8.9),
            ('Demon Slayer: Kimetsu no Yaiba', 2019, 8.6),
            ('My Hero Academia', 2016, 8.3),
            ('Gintama', 2006, 8.9),
            ('Haikyuu!!', 2014, 8.7),
            ('Mob Psycho 100', 2016, 8.6),
            ('Sword Art Online', 2012, 7.6),
            ('Fate/Zero', 2011, 8.6),
            ('Code Geass', 2006, 8.7),
            ('Clannad: After Story', 2008, 8.9),
            ('Monster', 2004, 8.7),
            ('Vinland Saga', 2019, 8.8),
            ('Paranoia Agent', 2004, 8.4),
            ('The Promised Neverland', 2019, 8.6),
            ('Made in Abyss', 2017, 8.8),
            ('Re:Zero - Starting Life in Another World', 2016, 8.4),
            ('Kaguya-sama: Love Is War', 2019, 8.6),
            ('Tokyo Ghoul', 2014, 7.9),
            ('Black Clover', 2017, 7.8),
            ('Baccano!', 2007, 8.4),
            ('Durarara!!', 2010, 8.2),
            ('Hajime no Ippo', 2000, 8.8),
            ('Akira', 1988, 8.5),
            ('The Disastrous Life of Saiki K.', 2016, 8.6),
            ('Toradora!', 2008, 8.6),
            ('Anohana: The Flower We Saw That Day', 2011, 8.6),
            ('KonoSuba: God\'s Blessing on This Wonderful World!', 2016, 8.6),
            ('Yuri!!! on ICE', 2016, 8.5),
            ('A Place Further Than the Universe', 2018, 8.7),
            ('The Ancient Magus\' Bride', 2017, 8.5),
            ('Fruits Basket', 2019, 8.6),
            ('March Comes in Like a Lion', 2016, 8.6),
            ('Little Witch Academia', 2017, 8.0),
            ('Kabaneri of the Iron Fortress', 2016, 7.8),
            ('The Seven Deadly Sins', 2014, 8.2),
            ('Guilty Crown', 2011, 7.6),
            ('Soul Eater', 2008, 8.2),
            ('Kyoukai no Kanata', 2013, 7.5)
        ])
        conn.commit()
        print("Örnek veriler başarıyla eklendi.")
    except Exception as e:
        print(f"Veri eklenirken hata oluştu: {e}")
    finally:
        conn.close()

def add_to_favorites(user_id, movie_name):
    """Bir animeyi favorilere ekler."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        # Film ID'sini bul
        cur.execute("SELECT movie_id FROM movie WHERE name = ?", (movie_name,))
        result = cur.fetchone()
        if result:
            movie_id = result[0]
            # Favorilere ekle
            cur.execute("INSERT OR IGNORE INTO favorites (user_id, movie_id) VALUES (?, ?)", (user_id, movie_id))
            conn.commit()
            print(f"{movie_name} favorilere eklendi.")
        else:
            print(f"{movie_name} adlı anime bulunamadı.")
    except Exception as e:
        print(f"Hata oluştu: {e}")
    finally:
        conn.close()

def remove_from_favorites(user_id, movie_name):
    """Bir animeyi favorilerden çıkarır."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        # Film ID'sini bul
        cur.execute("SELECT movie_id FROM movie WHERE name = ?", (movie_name,))
        result = cur.fetchone()
        if result:
            movie_id = result[0]
            # Favorilerden sil
            cur.execute("DELETE FROM favorites WHERE user_id = ? AND movie_id = ?", (user_id, movie_id))
            conn.commit()
            print(f"{movie_name} favorilerden silindi.")
        else:
                    print(f"{movie_name} adlı anime bulunamadı.")
    except Exception as e:
        print(f"Hata oluştu: {e}")
    finally:
        conn.close()

def get_favorites(user_id):
    """Bir kullanıcının favori animelerinin listesini getirir."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        # Favori filmleri getir
        cur.execute("""
            SELECT m.name, m.year, m.score
            FROM favorites f
            JOIN movie m ON f.movie_id = m.movie_id
            WHERE f.user_id = ?
        """, (user_id,))
        favorites = cur.fetchall()
        return favorites
    except Exception as e:
        print(f"Hata oluştu: {e}")
        return []
    finally:
        conn.close()

def search_movie(movie_name):
    """İsme göre anime arar."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        cur.execute("SELECT name, year, score FROM movie WHERE name LIKE ?", ('%' + movie_name + '%',))
        results = cur.fetchall()
        return results
    except Exception as e:
        print(f"Hata oluştu: {e}")
        return []
    finally:
        conn.close()

def list_all_movies():
    """Tüm animeleri listeler."""
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    try:
        cur.execute("SELECT name, year, score FROM movie")
        results = cur.fetchall()
        return results
    except Exception as e:
        print(f"Hata oluştu: {e}")
        return []
    finally:
        conn.close()

if __name__ == '__main__':
    create_tables()
    insert_movie_data()
    user_id = 1

    all_movies = list_all_movies()
    print("\nTüm Animeler:")
    for movie in all_movies:
        print(f"- {movie[0]} ({movie[1]}, {movie[2]})")
    a=input("Hangi anime favorilere eklensin: ")
    b=input("2.olarak hangi anime favorilere eklensin: ")
    add_to_favorites(user_id, a)
    add_to_favorites(user_id, b)
    favorites = get_favorites(user_id)
    print("\nFavori Animeler:")
    for movie in favorites:
        print(f"- {movie[0]} ({movie[1]}, {movie[2]})")
    c=input("Hangi anime favorilerden çıkarılsın: ")
    remove_from_favorites(user_id, c)
    favorites = get_favorites(user_id)
    print("\nGüncellenmiş Favori Animeler:")
    for movie in favorites:
        print(f"- {movie[0]} ({movie[1]}, {movie[2]})")

    arama =input("Hangi animeyi araştıralım:")
    search_term = arama
    search_results = search_movie(search_term)
    print(f"\n'{search_term}' Araması Sonuçları:")
    for movie in search_results:
        print(f"- {movie[0]} ({movie[1]}, {movie[2]})")

