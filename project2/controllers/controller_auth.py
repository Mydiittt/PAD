from models.model_user import check_login, register_user

def authenticate(username, password):
    return check_login(username, password)

# --- TAMBAHKAN KODE DI BAWAH INI ---
def handle_register(username, password, role):
    # Validasi jika ada kolom yang kosong
    if not username or not password or not role:
        return False, "Semua kolom harus diisi!"
    
    # Memanggil model untuk simpan data
    sukses = register_user(username, password, role)
    if sukses:
        return True, "Registrasi berhasil! Silakan login."
    else:
        return False, "Username sudah terdaftar! Gunakan yang lain."