import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from controllers.controller_report import fetch_attendance_report, ubah_status_absensi, hapus_data_absensi, export_ke_csv

class DosenDashboard:
    def __init__(self, root, username):
        self.root = root
        self.username = username
        self.root.title("Advanced Panel Dosen")
        self.root.geometry("900x550") # Sedikit diperlebar
        
        self.bg_utama = "#F4F6F7"
        self.root.configure(bg=self.bg_utama)
        
        # --- HEADER ---
        header_frame = tk.Frame(self.root, bg="#1A5276", height=70)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="Sistem Manajemen Presensi", font=("Segoe UI", 16, "bold"), bg="#1A5276", fg="white").pack(side="left", padx=20, pady=20)
        tk.Label(header_frame, text=f"👨‍🏫 Dosen: {username}", font=("Segoe UI", 12), bg="#1A5276", fg="#D4E6F1").pack(side="right", padx=20, pady=20)
        
        # --- MAIN CONTAINER ---
        main_frame = tk.Frame(self.root, bg=self.bg_utama)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # --- KONTROL ATAS (TOMBOL AKSI UTAMA) ---
        top_ctrl_frame = tk.Frame(main_frame, bg=self.bg_utama)
        top_ctrl_frame.pack(fill="x", pady=(0, 10))
        
        tk.Label(top_ctrl_frame, text="Rekapitulasi Kehadiran", font=("Segoe UI", 14, "bold"), bg=self.bg_utama, fg="#2C3E50").pack(side="left")
        
        # Tombol Export CSV (Fitur WOW)
        btn_export = tk.Button(top_ctrl_frame, text="📥 Export ke Excel/CSV", command=self.proses_export, bg="#27AE60", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2")
        btn_export.pack(side="right", padx=(10, 0), ipady=4, ipadx=10)
        btn_export.bind("<Enter>", lambda e: btn_export.config(bg="#2ECC71"))
        btn_export.bind("<Leave>", lambda e: btn_export.config(bg="#27AE60"))
        
        # Tombol Refresh
        btn_refresh = tk.Button(top_ctrl_frame, text="↻ Perbarui", command=self.muat_data, bg="#2980B9", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2")
        btn_refresh.pack(side="right", ipady=4, ipadx=10)
        
        # --- SPLIT KIRI (TABEL) & KANAN (PANEL AKSI) ---
        split_frame = tk.Frame(main_frame, bg=self.bg_utama)
        split_frame.pack(fill="both", expand=True)
        
        # Frame Tabel (Kiri)
        table_frame = tk.Frame(split_frame, bg="white", highlightthickness=1, highlightbackground="#D5D8DC")
        table_frame.pack(side="left", fill="both", expand=True, padx=(0, 15))
        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=30, borderwidth=0)
        style.map("Treeview", background=[("selected", "#AED6F1")])
        style.configure("Treeview.Heading", background="#E5E7E9", font=("Segoe UI", 10, "bold"))
        
        kolom = ("id", "username", "tanggal", "waktu", "status")
        self.tree = ttk.Treeview(table_frame, columns=kolom, show="headings", style="Treeview")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("username", text="Nama")
        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("waktu", text="Waktu")
        self.tree.heading("status", text="Status")
        
        self.tree.column("id", width=40, anchor="center")
        self.tree.column("username", width=150, anchor="w")
        self.tree.column("tanggal", width=100, anchor="center")
        self.tree.column("waktu", width=100, anchor="center")
        self.tree.column("status", width=90, anchor="center")
        
        self.tree.pack(fill="both", expand=True, padx=1, pady=1)
        
        # Frame Aksi (Kanan) - Fitur Edit & Hapus
        action_frame = tk.Frame(split_frame, bg="white", width=200, highlightthickness=1, highlightbackground="#D5D8DC")
        action_frame.pack(side="right", fill="y")
        action_frame.pack_propagate(False) # Kunci ukuran frame
        
        tk.Label(action_frame, text="Aksi Cepat", font=("Segoe UI", 12, "bold"), bg="white", fg="#2C3E50").pack(pady=(20, 15))
        
        # Panduan
        tk.Label(action_frame, text="1. Klik data di tabel\n2. Pilih aksi di bawah", font=("Segoe UI", 9), bg="white", fg="#7F8C8D", justify="center").pack(pady=(0, 20))
        
        # Tombol Edit
        btn_edit = tk.Button(action_frame, text="✏️ Edit Status", command=self.proses_edit, bg="#F39C12", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2")
        btn_edit.pack(fill="x", padx=20, pady=5, ipady=5)
        
        # Tombol Hapus
        btn_hapus = tk.Button(action_frame, text="🗑️ Hapus Data", command=self.proses_hapus, bg="#E74C3C", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2")
        btn_hapus.pack(fill="x", padx=20, pady=5, ipady=5)

        # --- TAMBAHKAN TOMBOL LOGOUT DI SINI ---
        btn_logout = tk.Button(action_frame, text="🚪 Logout", command=self.aksi_logout, 
                               bg="#2C3E50", fg="white", font=("Segoe UI", 10, "bold"), 
                               relief="flat", cursor="hand2")
        btn_logout.pack(fill="x", padx=20, pady=20, ipady=5) # pady 20 memberikan jarak dari tombol hapus

        self.muat_data()
        
    def muat_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        data_absensi = fetch_attendance_report()
        for baris in data_absensi:
            # Beri sedikit spasi pada nama agar rapi
            baris_list = list(baris)
            baris_list[1] = f"  {baris_list[1]}" 
            self.tree.insert("", tk.END, values=baris_list)

    def get_selected_id(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Silakan pilih data di tabel terlebih dahulu!")
            return None
        # Mengambil ID dari baris yang dipilih (Index ke-0)
        return self.tree.item(selected_item)['values'][0]

    def proses_edit(self):
        id_absen = self.get_selected_id()
        if id_absen:
            # Meminta status baru menggunakan Pop-up sederhana
            status_baru = simpledialog.askstring("Edit Status", "Masukkan status baru (Hadir/Izin/Sakit/Alpa):", parent=self.root)
            if status_baru: # Jika dosen tidak membatalkan
                ubah_status_absensi(id_absen, status_baru.capitalize())
                messagebox.showinfo("Sukses", "Status berhasil diperbarui!")
                self.muat_data()

    def proses_hapus(self):
        id_absen = self.get_selected_id()
        if id_absen:
            # Konfirmasi sebelum menghapus
            konfirmasi = messagebox.askyesno("Konfirmasi Hapus", f"Apakah Anda yakin ingin menghapus data absen dengan ID {id_absen}?", parent=self.root)
            if konfirmasi:
                hapus_data_absensi(id_absen)
                messagebox.showinfo("Sukses", "Data berhasil dihapus!")
                self.muat_data()
    
    def aksi_logout(self):
        # Membersihkan semua widget yang ada di root saat ini
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Import LoginView di sini untuk menghindari circular import
        from views.view_login import LoginView
        LoginView(self.root)
                
    def proses_export(self):
        # Membuka jendela dialog penyimpanan file
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv"), ("Semua File", "*.*")],
            title="Simpan Laporan Absensi",
            initialfile="Laporan_Absensi_Mahasiswa.csv"
        )
        if filepath: # Jika dosen memilih lokasi simpan
            sukses, pesan = export_ke_csv(filepath)
            if sukses:
                messagebox.showinfo("Export Berhasil", f"File berhasil disimpan di:\n{filepath}")
            else:
                messagebox.showerror("Export Gagal", pesan)