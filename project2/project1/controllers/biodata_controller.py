class BiodataController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Langsung load dan tampilkan data dari Model ke View saat aplikasi jalan
        self.sync_model_to_view()

    def sync_model_to_view(self):
        """Mengambil data dari Model dan menampilkannya ke View"""
        self.view.render_data(
            self.model.nama,
            self.model.nim,
            self.model.umur,
            self.model.jurusan,
            self.model.hobi,
            self.model.email,
            self.model.github,
            self.model.instagram,
            self.model.tiktok,
            self.model.jenis_kelamin
        )