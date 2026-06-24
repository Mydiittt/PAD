class BiodataModel:
    def __init__(self):
        self._nama = "Haikal Aditya"
        self._nim = "21230018"
        self._umur = "21"
        self._jurusan = "Teknik Informatika"
        self._hobi = "Membaca dan Berenang"
        self._email = "haikaladitya305@gmail.com"
        self._github = "https://github.com/Mydiittt"
        self._instagram = "@mydiittt"
        self._tiktok = "@mydiittt"
        self._jenis_kelamin = "Laki-laki"

    # Encapsulation menggunakan Properti Getter & Setter
    @property
    def nama(self):
        return self._nama
    
    @nama.setter
    def nama(self, value):
        self._nama = value

    @property
    def nim(self):
        return self._nim

    @nim.setter
    def nim(self, value):
        self._nim = value

    @property
    def jurusan(self):
        return self._jurusan
    
    @jurusan.setter
    def jurusan(self, value):
        self._jurusan = value

    @property
    def umur(self):
        return self._umur
    
    @umur.setter
    def umur(self, value):
        
        self._umur = value

    @property
    def hobi(self):
        return self._hobi
    
    @hobi.setter
    def hobi(self, value):
        self._hobi = value


    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def instagram(self):
        return self._instagram

    @instagram.setter
    def instagram(self, value):
        self._instagram = value

    @property
    def tiktok(self):
        return self._tiktok

    @tiktok.setter
    def tiktok(self, value):
        self._tiktok = value

    @property
    def github(self):
        return self._github

    @github.setter
    def github(self, value):
        self._github = value

    @property
    def jenis_kelamin(self):
        return self._jenis_kelamin

    @jenis_kelamin.setter
    def jenis_kelamin(self, value):
        self._jenis_kelamin = value