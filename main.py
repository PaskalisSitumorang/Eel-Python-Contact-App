import eel
import mysql.connector
from mysql.connector import Error

# ==========================
# KONFIGURASI DATABASE
# ==========================
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # ubah sesuai MySQL Anda
        password="",          # ubah sesuai MySQL Anda
        database="kontak_app"
    )

# ==========================
# API PYTHON UNTUK DIPANGGIL JS
# ==========================
@eel.expose
def tambah_kontak(nama, telepon):

    try:
        conn = connect_db()
        cursor = conn.cursor()

        # Query 1 – cek duplikasi nama
        cursor.execute("SELECT COUNT(*) FROM kontak WHERE nama = %s", (nama,))
        jumlah = cursor.fetchone()[0]

        if jumlah > 0:
            return {"status": "error", "msg": "Nama sudah ada!"}

        # Query 2 – insert kontak baru
        cursor.execute(
            "INSERT INTO kontak (nama, telepon) VALUES (%s, %s)",
            (nama, telepon)
        )
        conn.commit()

        return {"status": "ok", "msg": "Kontak berhasil ditambahkan"}

    except Error as e:
        return {"status": "error", "msg": str(e)}

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


@eel.expose
def ambil_kontak():
    try:
        conn = connect_db()
        cursor = conn.cursor()

        # Query 1 – ambil semua kontak
        cursor.execute("SELECT id, nama, telepon, dibuat FROM kontak ORDER BY id DESC")
        kontak = cursor.fetchall()

        # Query 2 – hitung total kontak
        cursor.execute("SELECT COUNT(*) FROM kontak")
        total = cursor.fetchone()[0]

        result = {"total": total, "data": []}

        for row in kontak:
            result["data"].append({
                "id": row[0],
                "nama": row[1],
                "telepon": row[2],
                "dibuat": str(row[3])
            })

        return result

    except Error as e:
        return {"status": "error", "msg": str(e)}

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


@eel.expose
def hapus_kontak(kontak_id):

    try:
        conn = connect_db()
        cursor = conn.cursor()

        # Query 1 – cek keberadaan
        cursor.execute("SELECT COUNT(*) FROM kontak WHERE id=%s", (kontak_id,))
        ada = cursor.fetchone()[0]

        if ada == 0:
            return {"status": "error", "msg": "Kontak tidak ditemukan"}

        # Query 2 – delete kontak
        cursor.execute("DELETE FROM kontak WHERE id=%s", (kontak_id,))
        conn.commit()

        return {"status": "ok", "msg": "Kontak dihapus"}

    except Error as e:
        return {"status": "error", "msg": str(e)}

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# ==========================
# MENJALANKAN EEL
# ==========================
eel.init("web")

eel.start("index.html", size=(500, 650), port=8080)
