from database import get_connection
import sqlite3

def check_login(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user

# --- TAMBAHKAN KODE DI BAWAH INI ---
def register_user(username, password, role):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, password, role))
        conn.commit()
        sukses = True
    except sqlite3.IntegrityError as e:
        # Menangkap error khusus jika username sama
        print(f"Peringatan Database (Integrity): {e}") 
        sukses = False
    except Exception as e:
        # Menangkap error lain jika ada masalah sistem/tabel
        print(f"Error Sistem: {e}") 
        sukses = False
    finally:
        conn.close()
    
    return sukses