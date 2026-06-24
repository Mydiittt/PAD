import tkinter as tk
from tkinter import messagebox, ttk
from controllers.controller_auth import authenticate, handle_register
from views.view_mahasiswa_dashboard import MahasiswaDashboard
from views.view_dosen_dashboard import DosenDashboard

class LoginView:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Absensi Terpadu")
        self.root.geometry("500x550")
        
        # === PALET WARNA MODERN (SOFT BLUE) ===
        self.bg_utama = "#E3F2FD"      # Biru sangat lembut (Background)
        self.bg_kartu = "#FFFFFF"      # Putih bersih (Form)
        self.teks_utama = "#154360"    # Biru Dongker / Navy (Teks Judul)
        self.teks_sekunder = "#7F8C8D" # Abu-abu elegan (Teks Panduan)
        self.btn_primer = "#5DADE2"    # Soft Blue (Tombol Utama)
        self.btn_hover = "#3498DB"     # Soft Blue Sedikit Gelap (Saat kursor di atas tombol)
        
        # Pengaturan Font
        self.font_judul = ("Segoe UI", 18, "bold")
        self.font_teks = ("Segoe UI", 11)
        self.font_kecil = ("Segoe UI", 9)
        
        # Menerapkan warna background ke window utama
        self.root.configure(bg=self.bg_utama)
        
        # === MEMBUAT KARTU (CARD) DI TENGAH LAYAR ===
        self.card = tk.Frame(self.root, bg=self.bg_kartu, padx=40, pady=40, relief="flat")
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=380)
        
        # --- HEADER L0GIN ---
        tk.Label(self.card, text="Selamat Datang", font=self.font_judul, bg=self.bg_kartu, fg=self.teks_utama).pack(pady=(0, 5))
        tk.Label(self.card, text="Silakan masuk ke akun Anda", font=self.font_kecil, bg=self.bg_kartu, fg=self.teks_sekunder).pack(pady=(0, 30))
        
        # --- FORM USERNAME ---
        tk.Label(self.card, text="Username", font=self.font_teks, bg=self.bg_kartu, fg=self.teks_utama).pack(anchor="w")
        self.entry_user = tk.Entry(self.card, font=self.font_teks, bg="#F2F3F4", fg="#2C3E50", relief="flat", highlightthickness=1, highlightbackground="#D5D8DC")
        self.entry_user.pack(fill="x", pady=(5, 15), ipady=8) # ipady untuk memperlebar tinggi kolom
        
        # --- FORM PASSWORD ---
        tk.Label(self.card, text="Password", font=self.font_teks, bg=self.bg_kartu, fg=self.teks_utama).pack(anchor="w")
        self.entry_pass = tk.Entry(self.card, show="•", font=self.font_teks, bg="#F2F3F4", fg="#2C3E50", relief="flat", highlightthickness=1, highlightbackground="#D5D8DC")
        self.entry_pass.pack(fill="x", pady=(5, 25), ipady=8)
        
        # --- TOMBOL MASUK ---
        self.btn_login = tk.Button(self.card, text="MASUK", command=self.aksi_login, bg=self.btn_primer, fg="white", font=("Segoe UI", 11, "bold"), relief="flat", cursor="hand2")
        self.btn_login.pack(fill="x", pady=(0, 15), ipady=8)
        
        # Event Hover untuk Tombol Login
        self.btn_login.bind("<Enter>", lambda e: self.btn_login.config(bg=self.btn_hover))
        self.btn_login.bind("<Leave>", lambda e: self.btn_login.config(bg=self.btn_primer))
        
        # --- TOMBOL REGISTRASI ---
        frame_daftar = tk.Frame(self.card, bg=self.bg_kartu)
        frame_daftar.pack(fill="x", pady=(10, 0))
        
        tk.Label(frame_daftar, text="Belum punya akun?", font=self.font_kecil, bg=self.bg_kartu, fg=self.teks_sekunder).pack(side="left", padx=(30, 5))
        btn_daftar = tk.Button(frame_daftar, text="Daftar di sini", command=self.buka_registrasi, bg=self.bg_kartu, fg=self.btn_primer, font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", activebackground=self.bg_kartu, activeforeground=self.btn_hover, borderwidth=0)
        btn_daftar.pack(side="left")

    def pools_halaman(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def aksi_login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()
        
        akun = authenticate(username, password)
        if akun:
            role_akun = akun[3]
            messagebox.showinfo("Berhasil", f"Login berhasil! Selamat datang {username}.")
            self.pools_halaman()
            
            if role_akun == "mahasiswa":
                MahasiswaDashboard(self.root, username)
            elif role_akun == "dosen":
                DosenDashboard(self.root, username)
        else:
            messagebox.showerror("Kesalahan", "Kombinasi Username atau Password salah!")


    # === JENDELA POP-UP REGISTRASI MODERN ===
    def buka_registrasi(self):
        reg_window = tk.Toplevel(self.root)
        reg_window.title("Registrasi Akun")
        reg_window.geometry("450x550")
        reg_window.configure(bg=self.bg_utama)
        
        # Memaksa fokus ke jendela registrasi
        reg_window.transient(self.root)
        reg_window.grab_set()
        
        card_reg = tk.Frame(reg_window, bg=self.bg_kartu, padx=40, pady=40, relief="flat")
        card_reg.place(relx=0.5, rely=0.5, anchor="center", width=380)
        
        tk.Label(card_reg, text="Buat Akun Baru", font=self.font_judul, bg=self.bg_kartu, fg=self.teks_utama).pack(pady=(0, 5))
        tk.Label(card_reg, text="Lengkapi data di bawah ini", font=self.font_kecil, bg=self.bg_kartu, fg=self.teks_sekunder).pack(pady=(0, 25))
        
        tk.Label(card_reg, text="Username", font=self.font_teks, bg=self.bg_kartu, fg=self.teks_utama).pack(anchor="w")
        entry_reg_user = tk.Entry(card_reg, font=self.font_teks, bg="#F2F3F4", relief="flat", highlightthickness=1, highlightbackground="#D5D8DC")
        entry_reg_user.pack(fill="x", pady=(5, 15), ipady=8)
        
        tk.Label(card_reg, text="Password", font=self.font_teks, bg=self.bg_kartu, fg=self.teks_utama).pack(anchor="w")
        entry_reg_pass = tk.Entry(card_reg, show="•", font=self.font_teks, bg="#F2F3F4", relief="flat", highlightthickness=1, highlightbackground="#D5D8DC")
        entry_reg_pass.pack(fill="x", pady=(5, 15), ipady=8)
        
        tk.Label(card_reg, text="Peran (Role)", font=self.font_teks, bg=self.bg_kartu, fg=self.teks_utama).pack(anchor="w")
        
        # Style modern untuk Combobox
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TCombobox", fieldbackground="#F2F3F4", background="#FFFFFF", borderwidth=0)
        
        combo_role = ttk.Combobox(card_reg, values=["mahasiswa", "dosen"], state="readonly", font=self.font_teks)
        combo_role.pack(fill="x", pady=(5, 25))
        
        def proses_registrasi():
            user_baru = entry_reg_user.get()
            pass_baru = entry_reg_pass.get()
            role_baru = combo_role.get()
            
            sukses, pesan = handle_register(user_baru, pass_baru, role_baru)
            if sukses:
                messagebox.showinfo("Sukses", pesan)
                reg_window.destroy()
            else:
                messagebox.showerror("Gagal", pesan)
                
        btn_reg = tk.Button(card_reg, text="DAFTAR SEKARANG", command=proses_registrasi, bg=self.btn_primer, fg="white", font=("Segoe UI", 11, "bold"), relief="flat", cursor="hand2")
        btn_reg.pack(fill="x", pady=(0, 10), ipady=8)
        
        # Event Hover Tombol Daftar
        btn_reg.bind("<Enter>", lambda e: btn_reg.config(bg=self.btn_hover))
        btn_reg.bind("<Leave>", lambda e: btn_reg.config(bg=self.btn_primer))