import csv
from models.model_absensi import get_all_absensi, update_absensi, delete_absensi

def fetch_attendance_report():
    return get_all_absensi()

def ubah_status_absensi(id_absen, status_baru):
    update_absensi(id_absen, status_baru)
    return True

def hapus_data_absensi(id_absen):
    delete_absensi(id_absen)
    return True

def export_ke_csv(filepath):
    try:
        data = get_all_absensi()
        # Membuka file untuk ditulis
        with open(filepath, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Menulis Header (Judul Kolom)
            writer.writerow(['ID', 'Nama Mahasiswa', 'Tanggal', 'Waktu', 'Status Kehadiran'])
            # Menulis isi data
            writer.writerows(data)
        return True, "Data berhasil diexport!"
    except Exception as e:
        return False, f"Gagal mengekspor data: {e}"