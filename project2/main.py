import tkinter as tk
from database import create_tables
from views.view_login import LoginView

def main():
    # Menginisialisasi database dan struktur tabel sebelum aplikasi GUI muncul
    create_tables()
    
    # Menyiapkan instansiasi utama komponen Tkinter
    root = tk.Tk()
    
    # Memanggil tampilan halaman login awal
    app = LoginView(root)
    
    # Menjaga aplikasi agar tetap berjalan di background
    root.mainloop()

if __name__ == "__main__":
    main()