import tkinter as tk
import os # Tambahkan library ini untuk mengecek path
import webbrowser
from urllib.parse import quote
from PIL import Image, ImageTk

class BiodataView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Biodata Diri")
        self.geometry("520x320")
        self.configure(bg="#f8f9fa")
        
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        
        self.main_frame = tk.Frame(self, bg="#f8f9fa")
        self.main_frame.grid(padx=20, pady=20, sticky="nsew")
        
        self._init_widgets()

    def _init_widgets(self):
        options = {'padx': 10, 'pady': 6, 'sticky': 'w'}
        
        # --- HEADER ---
        lbl_header = tk.Label(self.main_frame, text="PROFIL MAHASISWA", font=("Arial", 18, "bold"), bg="#f8f9fa", fg="#1f2937")
        lbl_header.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        # --- KARTU PROFIL ---
        card_frame = tk.Frame(self.main_frame, bg="#ffffff", bd=1, relief="solid")
        card_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(0, 20), ipadx=10, ipady=10)
        card_frame.columnconfigure(1, weight=1)

        photo_frame = tk.Frame(card_frame, bg="#f3f4f6")
        photo_frame.grid(row=0, column=0, rowspan=2, padx=(15, 20), pady=15, sticky="n")
        tk.Label(photo_frame, text="FOTO", font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#374151").pack(pady=(0, 8))
        
        # PERBAIKAN 1: Jadikan canvas sebagai variabel class (self)
        self.photo_canvas = tk.Canvas(photo_frame, width=112, height=200, bg="#d1d5db", highlightthickness=0)
        self.photo_canvas.pack()
        self.photo_canvas.create_rectangle(6, 6, 106, 196, fill="#ffffff", outline="#9ca3af")
        # Simpan id text agar bisa diubah jika error
        self.canvas_text = self.photo_canvas.create_text(56, 100, text="9x16", fill="#6b7280", font=("Arial", 14, "bold"))

        info_frame = tk.Frame(card_frame, bg="#ffffff")
        info_frame.grid(row=0, column=1, sticky="nsew", pady=15, padx=(0, 15))
        info_frame.columnconfigure(1, weight=1)

        tk.Label(info_frame, text="Nama:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=0, column=0, **options)
        self.lbl_nama = tk.Label(info_frame, text="", font=("Arial", 10), bg="#ffffff", fg="#111827")
        self.lbl_nama.grid(row=0, column=1, **options)

        tk.Label(info_frame, text="NIM:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=1, column=0, **options)
        self.lbl_nim = tk.Label(info_frame, text="", font=("Arial", 10), bg="#ffffff", fg="#111827")
        self.lbl_nim.grid(row=1, column=1, **options)

        tk.Label(info_frame, text="Jenis Kelamin:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=2, column=0, **options)
        self.lbl_jenis_kelamin = tk.Label(info_frame, text="", font=("Arial", 10), bg="#ffffff", fg="#111827")
        self.lbl_jenis_kelamin.grid(row=2, column=1, **options)

        tk.Label(info_frame, text="Umur:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=3, column=0, **options)
        self.lbl_umur = tk.Label(info_frame, text="", font=("Arial", 10), bg="#ffffff", fg="#111827")
        self.lbl_umur.grid(row=3, column=1, **options)

        tk.Label(info_frame, text="Jurusan:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=4, column=0, **options)
        self.lbl_jurusan = tk.Label(info_frame, text="", font=("Arial", 10), bg="#ffffff", fg="#111827")
        self.lbl_jurusan.grid(row=4, column=1, **options)

        tk.Label(info_frame, text="Hobi:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=5, column=0, **options)
        self.lbl_hobi = tk.Label(info_frame, text="", font=("Arial", 10), bg="#ffffff", fg="#111827")
        self.lbl_hobi.grid(row=5, column=1, **options)

        tk.Label(info_frame, text="Email:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=6, column=0, **options)
        self.lbl_email = tk.Label(info_frame, text="", font=("Arial", 10, "underline"), bg="#ffffff", fg="#2563eb", cursor="hand2")
        self.lbl_email.grid(row=6, column=1, **options)
        self.lbl_email.bind("<Button-1>", self._open_email)

        tk.Label(info_frame, text="GitHub:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=7, column=0, **options)
        self.lbl_github = tk.Label(info_frame, text="", font=("Arial", 10, "underline"), bg="#ffffff", fg="#2563eb", cursor="hand2")
        self.lbl_github.grid(row=7, column=1, **options)
        self.lbl_github.bind("<Button-1>", self._open_github)

        tk.Label(info_frame, text="Instagram:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=8, column=0, **options)
        self.lbl_instagram = tk.Label(info_frame, text="", font=("Arial", 10, "underline"), bg="#ffffff", fg="#2563eb", cursor="hand2")
        self.lbl_instagram.grid(row=8, column=1, **options)
        self.lbl_instagram.bind("<Button-1>", self._open_instagram)

        tk.Label(info_frame, text="TikTok:", font=("Arial", 10, "bold"), bg="#ffffff", fg="#1f2937").grid(row=9, column=0, **options)
        self.lbl_tiktok = tk.Label(info_frame, text="", font=("Arial", 10, "underline"), bg="#ffffff", fg="#2563eb", cursor="hand2")
        self.lbl_tiktok.grid(row=9, column=1, **options)
        self.lbl_tiktok.bind("<Button-1>", self._open_tiktok)

    def render_data(self, nama, nim, umur, jurusan, hobi, email, github, instagram, tiktok, jenis_kelamin):
        """Fungsi untuk update text label pada layar"""
        self.lbl_nama.config(text=nama)
        self.lbl_nim.config(text=nim)
        self.lbl_jenis_kelamin.config(text=jenis_kelamin)
        self.lbl_umur.config(text=f"{umur} Tahun")
        self.lbl_jurusan.config(text=jurusan)
        self.lbl_hobi.config(text=hobi)
        self.lbl_email.config(text=email)
        self.lbl_github.config(text=github)
        self.lbl_instagram.config(text=instagram)
        self.lbl_tiktok.config(text=tiktok)
        
        if path_foto := getattr(self, "_path_foto", None):
            self._update_photo(path_foto)

    def _update_photo(self, path_foto):
        """Fungsi untuk update foto pada canvas dengan crop ke rasio 9:16"""
        try:
            # Cek path relatif dan absolut
            if not os.path.exists(path_foto):
                # Coba path relatif dari direktori project
                path_foto = os.path.join(os.path.dirname(os.path.dirname(__file__)), path_foto)
                if not os.path.exists(path_foto):
                    full_path = os.path.abspath(path_foto)
                    print(f"ERROR: Foto tidak ditemukan!")
                    print(f"Cari di: {full_path}")
                    self.photo_canvas.itemconfig(self.canvas_text, text="Error:\nFile Tidak\nAda", fill="red")
                    return

            img = Image.open(path_foto).convert('RGB')
            
            # Crop ke rasio 9:16 (width:height)
            target_ratio = 9 / 16
            w, h = img.size
            current_ratio = w / h
            
            if current_ratio > target_ratio:
                # Gambar terlalu lebar -> crop dari sisi
                new_w = int(h * target_ratio)
                left = (w - new_w) // 2
                img = img.crop((left, 0, left + new_w, h))
            else:
                # Gambar terlalu tinggi -> crop dari atas/bawah
                new_h = int(w / target_ratio)
                top = (h - new_h) // 2
                img = img.crop((0, top, w, top + new_h))
            
            # Resize ke ukuran canvas
            img = img.resize((100, 190), Image.Resampling.LANCZOS)
            
            # Simpan referensi agar tidak garbage collected
            self.photo_imgtk = ImageTk.PhotoImage(img)
            
            # Hapus placeholder text dan tampilkan gambar di tengah canvas
            self.photo_canvas.delete(self.canvas_text)
            self.photo_canvas.create_image(56, 100, image=self.photo_imgtk)
            
        except Exception as e:
            print(f"Error loading photo: {e}")

    def _open_email(self, event=None):
        email = self.lbl_email.cget("text").strip()
        if not email:
            return

        # Langsung menuju halaman compose email dengan tujuan alamat ini
        gmail_compose = f"https://mail.google.com/mail/?view=cm&fs=1&tf=1&to={quote(email)}"
        outlook_compose = f"https://outlook.office.com/mail/deeplink/compose?to={quote(email)}"
        mailto_url = f"mailto:{quote(email)}"

        try:
            webbrowser.open(gmail_compose, new=1)
        except Exception:
            try:
                webbrowser.open(outlook_compose, new=1)
            except Exception:
                webbrowser.open(mailto_url, new=1)

    def _open_github(self, event=None):
        url = self.lbl_github.cget("text")
        if url:
            webbrowser.open(url)

    def _open_instagram(self, event=None):
        handle = self.lbl_instagram.cget("text").strip()
        if not handle:
            return

        if handle.startswith("http"):
            webbrowser.open(handle)
        else:
            webbrowser.open(f"https://www.instagram.com/{handle.lstrip('@')}")

    def _open_tiktok(self, event=None):
        handle = self.lbl_tiktok.cget("text").strip()
        if not handle:
            return

        if handle.startswith("http"):
            webbrowser.open(handle)
        else:
            webbrowser.open(f"https://www.tiktok.com/@{handle.lstrip('@')}")

    def set_photo(self, path_foto): 
        """Fungsi untuk set path foto dan update ke canvas"""
        self._path_foto = path_foto
        self._update_photo(path_foto)
