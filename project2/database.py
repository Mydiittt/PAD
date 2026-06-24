import sqlite3

def get_connection():
    return sqlite3.connect('absensi.db')

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Membuat tabel pengguna (Users)
    cursor.execute('''CREATE TABLE IF NOT EXISTS users 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                       username TEXT UNIQUE, 
                       password TEXT, 
                       role TEXT)''')
    
    # Membuat tabel riwayat absensi (Absensi)
    cursor.execute('''CREATE TABLE IF NOT EXISTS absensi 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                       username TEXT, 
                       tanggal TEXT, 
                       waktu TEXT, 
                       status TEXT)''')
    
    # Mengisi data dummy secara otomatis jika tabel user masih kosong (untuk pengujian)
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO users (username, password, role) VALUES ('dosen1', 'dosen123', 'dosen')")
        cursor.execute("INSERT INTO users (username, password, role) VALUES ('mhs1', 'mhs123', 'mahasiswa')")
        
    conn.commit()
    conn.close()