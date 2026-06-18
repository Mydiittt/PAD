# main.py
import tkinter as tk
from models.biodata_model import BiodataModel
from views.biodata_view import BiodataView
from controllers.biodata_controller import BiodataController

def main():
    # 1. Inisialisasi Model (Tempat penyimpanan data Zev)
    model = BiodataModel()
    
    # 2. Inisialisasi View (Aplikasi Tkinter Anda yang sudah di-upgrade)
    view = BiodataView()
    
    # 3. Hubungkan keduanya menggunakan Controller
    # Controller akan mengatur agar View menampilkan data dari Model
    app_logik = BiodataController(model, view)
    
    # 4. Load foto default dari images/profile.png
    view.set_photo("images/profile.png")
    
    # 5. Jalankan aplikasi (Looping utama Tkinter)
    view.mainloop()

if __name__ == "__main__":
    main()