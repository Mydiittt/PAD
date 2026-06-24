from database import get_connection

def insert_absensi(username, tanggal, waktu, status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO absensi (username, tanggal, waktu, status) VALUES (?, ?, ?, ?)",
                   (username, tanggal, waktu, status))
    conn.commit()
    conn.close()

def get_all_absensi():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM absensi")
    data = cursor.fetchall()
    conn.close()
    return data

# --- TAMBAHKAN KODE DI BAWAH INI ---
def update_absensi(id_absen, status_baru):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE absensi SET status=? WHERE id=?", (status_baru, id_absen))
    conn.commit()
    conn.close()

def delete_absensi(id_absen):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM absensi WHERE id=?", (id_absen,))
    conn.commit()
    conn.close()