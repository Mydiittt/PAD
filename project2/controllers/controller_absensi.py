from datetime import datetime
from models.model_absensi import insert_absensi

def submit_absensi(username, status):
    now = datetime.now()
    tanggal = now.strftime("%Y-%m-%d")
    waktu = now.strftime("%H:%M:%S")
    insert_absensi(username, tanggal, waktu, status)
    return True