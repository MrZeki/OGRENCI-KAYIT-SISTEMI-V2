import sqlite3
import random

conn = sqlite3.connect("C:/Users/zeki/Documents/sqlite/Ogrenci2.db")
Cursor = conn.cursor()
Cursor.execute("""CREATE TABLE IF NOT EXISTS Ogrenci(
id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
ad TEXT,
yas INTEGER,
no INTEGER
)""")

while True:
    print("Yapmak istediginiz islem nedir;")
    print("1-Kayit\n2-Sorgulama\n3-Silme\n4-Cikis")

    i = int(input("Islem = "))
    try:
        if i == 1:
            try:
                # Mevcut okul numaralarını al
                Cursor.execute("SELECT no FROM Ogrenci")
                mevcut_numaralar = [row[0] for row in Cursor.fetchall()]

                # Benzersiz numara üret
                while True:
                    r = random.randint(100, 300)
                    if r not in mevcut_numaralar:
                        break

                print("Kayit Islemlerine Hos Geldiniz")
                a = input("Ogrencinin adi = ")
                y = int(input("Ogrencinin yasi = "))
                Cursor.execute("INSERT INTO Ogrenci(ad, yas, no) VALUES (?, ?, ?)", (a, y, r))
                conn.commit()
                print("Ogrenci Basariyla Eklendi.")
            except:
                print("Ogrenci Eklenemedi")

        elif i == 2:
            print("Sorgulama Islemlerine Hos Geldiniz")
            x = input("Aradiginiz ogrencinin Adi = ")
            y = int(input("Ogrencinin Yasi = "))
            nn = int(input("Ogrencinin No = "))
            Cursor.execute("SELECT * FROM Ogrenci WHERE ad = ? and yas = ? and no = ?", (x, y, nn))
            s = Cursor.fetchall()
            if not s:
                print("Ogrenci Kayitli degil")
            else:
                print("Ogrenci Kayitli")
            for pp in s:
                print(pp)

        elif i == 3:
            print("Ogrenci Silme Islemine Hos Geldiniz")
            d1 = input("Silmek istediginiz ogrencinin adi = ")
            d2 = int(input("Silmek istediginiz ogrencinin yasi = "))
            d3 = int(input("Silmek istediginiz ogrencinin okul no = "))
            Cursor.execute("DELETE FROM Ogrenci WHERE ad = ? and yas = ? and no = ?", (d1, d2, d3))
            if Cursor.rowcount > 0:
                print("Öğrenci silindi")
            else:
                print("Öğrenci bulunamadı / silinemedi")
            Cursor.execute("SELECT * FROM Ogrenci")
            p = Cursor.fetchall()
            print(p)

        elif i == 4:
            break

        else:
            print("Hatali islem")
    except:
        print("Yanlis islem")

conn.commit()
