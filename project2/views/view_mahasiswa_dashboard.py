import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from controllers.controller_absensi import submit_absensi

class MahasiswaDashboard:
    def __init__(self, root, username):
        self.root = root
        self.username = username
        self.root.title("Portal Mahasiswa - Presensi")
        self.root.geometry("600x450")
        
        # Palet Warna Modern
        self.bg_utama = "#F4F6F7"
        self.bg_kartu = "#FFFFFF"
        self.teks_utama = "#2C3E50"
        self.teks_sekunder = "#7F8C8D"
        
        self.root.configure(bg=self.bg_utama)
        
        # --- HEADER ---
        header_frame = tk.Frame(self.root, bg="#5DADE2", height=100)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False) # Mencegah frame menyusut
        
        tk.Label(header_frame, text=f"Halo, {username}!", font=("Segoe UI", 20, "bold"), bg="#5DADE2", fg="white").pack(side="left", padx=30, pady=25)
        
        # --- HEADER ---
        header_frame = tk.Frame(self.root, bg="#5DADE2", height=100)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text=f"Halo, {username}!", font=("Segoe UI", 20, "bold"), bg="#5DADE2", fg="white").pack(side="left", padx=30, pady=25)
        
        tgl_sekarang = datetime.now().strftime("%A, %d %b %Y")
        tk.Label(header_frame, text=tgl_sekarang, font=("Segoe UI", 12), bg="#5DADE2", fg="#EBF5FB").pack(side="right", padx=30, pady=30)
        
        # --- TAMBAHKAN TOMBOL LOGOUT DI SINI ---
        btn_logout = tk.Button(header_frame, text="Logout", command=self.aksi_logout, 
                               bg="#C0392B", fg="white", font=("Segoe UI", 9, "bold"), 
                               relief="flat", cursor="hand2", padx=10)
        btn_logout.pack(side="right", padx=(0, 10))
        
        # Tanggal Hari Ini
        tgl_sekarang = datetime.now().strftime("%A, %d %b %Y")
        tk.Label(header_frame, text=tgl_sekarang, font=("Segoe UI", 12), bg="#5DADE2", fg="#EBF5FB").pack(side="right", padx=30, pady=30)
        
        # --- MAIN CONTENT KARTU ---
        main_frame = tk.Frame(self.root, bg=self.bg_utama)
        main_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        tk.Label(main_frame, text="Pilih Status Kehadiran Anda Hari Ini:", font=("Segoe UI", 12, "bold"), bg=self.bg_utama, fg=self.teks_utama).pack(anchor="w", pady=(0, 15))
        
        # Frame untuk tombol-tombol presensi agar berjejer rapi
        btn_frame = tk.Frame(main_frame, bg=self.bg_utama)
        btn_frame.pack(fill="x", pady=10)
        
        # Fungsi pembantu untuk membuat tombol bergaya kartu
        def buat_tombol(parent, teks, warna_bg, warna_hover):
            btn = tk.Button(parent, text=teks, bg=warna_bg, fg="white", font=("Segoe UI", 12, "bold"), relief="flat", cursor="hand2")
            btn.pack(side="left", expand=True, fill="both", padx=10, ipady=15)
            btn.bind("<Enter>", lambda e: btn.config(bg=warna_hover))
            btn.bind("<Leave>", lambda e: btn.config(bg=warna_bg))
            btn.config(command=lambda: self.proses_absen(teks))
            return btn

        # Tombol Hadir (Hijau)
        buat_tombol(btn_frame, "Hadir", "#2ECC71", "#27AE60")
        
        # Tombol Izin (Oranye)
        buat_tombol(btn_frame, "Izin", "#F39C12", "#E67E22")
        
        # Tombol Sakit (Merah)
        buat_tombol(btn_frame, "Sakit", "#E74C3C", "#C0392B")
        
        # --- INFO TAMBAHAN ---
        info_frame = tk.Frame(main_frame, bg=self.bg_kartu, relief="flat", highlightthickness=1, highlightbackground="#D5D8DC")
        info_frame.pack(fill="x", pady=30, ipady=10)
        tk.Label(info_frame, text="💡 Pastikan Anda melakukan presensi sesuai jadwal mata kuliah.", font=("Segoe UI", 10), bg=self.bg_kartu, fg=self.teks_sekunder).pack(pady=10)

    def aksi_logout(self):
        # Membersihkan semua widget yang ada di root saat ini
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Import LoginView di sini untuk menghindari circular import
        from views.view_login import LoginView
        LoginView(self.root)
    def proses_absen(self, status):
        if submit_absensi(self.username, status):
            messagebox.showinfo("Presensi Berhasil", f"Status '{status}' Anda untuk hari ini telah tercatat di sistem.", parent=self.root)