from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'kunci_rahasia_bukan_pria_luar_negeri'  # Diperlukan untuk flash message

# Database sementara untuk menyimpan object mahasiswa yang berhasil daftar
daftar_mahasiswa = []

class Mahasiswa:
    def __init__(self, nama, nim, email, password, jurusan, jenis_kelamin, hobi, alamat):
        self.nama = nama
        self.nim = nim
        self.email = email
        self.password = password
        self.jurusan = jurusan
        self.jenis_kelamin = jenis_kelamin
        self.hobi = hobi if hobi else [] # Memastikan hobi berupa list
        self.alamat = alamat

    def validasi_nama(self):
        if not self.nama:
            return "Nama lengkap tidak boleh kosong."
        if len(self.nama) < 3:
            return "Nama minimal 3 karakter."
        return True

    def validasi_nim(self):
        if not self.nim:
            return "NIM tidak boleh kosong."
        if not self.nim.isdigit():
            return "NIM harus berupa angka."
        if len(self.nim) != 8:
            return "NIM harus tepat 10 digit."
        return True

    def validasi_email(self):
        if not self.email:
            return "Email tidak boleh kosong."
        if '@' not in self.email or '.' not in self.email:
            return "Email tidak valid (harus mengandung '@' dan '.')."
        return True

    def validasi_password(self):
        if not self.password:
            return "Password tidak boleh kosong."
        if len(self.password) < 8:
            return "Password minimal 8 karakter."
        return True

    def validasi_alamat(self):
        if not self.alamat:
            return "Alamat tidak boleh kosong."
        if len(self.alamat) < 5:
            return "Alamat minimal 10 karakter."
        return True

    def cek_nim(self):
        """Bonus Challenge: Mengecek apakah NIM sudah terdaftar di database list"""
        for mhs in daftar_mahasiswa:
            if mhs.nim == self.nim:
                return False
        return True

    def validasi(self):
        """Menggabungkan semua pengecekan validasi"""
        errors = []
        
        res_nama = self.validasi_nama()
        if res_nama != True: errors.append(res_nama)
            
        res_nim = self.validasi_nim()
        if res_nim != True: 
            errors.append(res_nim)
        else:
            # Jika format NIM sudah benar, baru cek keunikan NIM (Bonus)
            if not self.cek_nim():
                errors.append("NIM sudah terdaftar!")

        res_email = self.validasi_email()
        if res_email != True: errors.append(res_email)
            
        res_password = self.validasi_password()
        if res_password != True: errors.append(res_password)
            
        if not self.jurusan:
            errors.append("Jurusan wajib dipilih.")
            
        if not self.jenis_kelamin:
            errors.append("Jenis kelamin wajib dipilih.")
            
        res_alamat = self.validasi_alamat()
        if res_alamat != True: errors.append(res_alamat)
            
        return errors

    def tampilkan_info(self):
        """Mengembalikan data dalam bentuk dictionary untuk mempermudah render template"""
        return {
            "nama": self.nama,
            "nim": self.nim,
            "email": self.email,
            "jurusan": self.jurusan,
            "jenis_kelamin": self.jenis_kelamin,
            "hobi": ", ".join(self.hobi) if self.hobi else "-",
            "alamat": self.alamat
        }


# --- PERBAIKAN DI SINI: range_callback dihapus ---
@app.route('/')
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Ambil data dari form handling
        nama = request.form.get('nama', '').strip()
        nim = request.form.get('nim', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        jurusan = request.form.get('jurusan', '')
        jenis_kelamin = request.form.get('jenis_kelamin', '')
        hobi = request.form.getlist('hobi') # Mengambil banyak nilai dari checkbox
        alamat = request.form.get('alamat', '').strip()

        # Instansiasi Object Mahasiswa (OOP)
        mahasiswa_baru = Mahasiswa(nama, nim, email, password, jurusan, jenis_kelamin, hobi, alamat)
        
        # Jalankan validasi
        kumpulan_error = mahasiswa_baru.validasi()

        if kumpulan_error:
            # Jika ada error, tampilkan semua via flash message
            for err in kumpulan_error:
                flash(err, 'danger')
            # Kembalikan data inputan lama agar user tidak capek mengetik ulang
            return render_template('form.html', old_data=request.form)
        else:
            # Jika valid, simpan object ke list database sementara
            daftar_mahasiswa.append(mahasiswa_baru)
            flash("Registrasi berhasil dilakukan", "success")
            return redirect(url_for('hasil'))

    return render_template('form.html', old_data={})

@app.route('/hasil')
def hasil():
    # Mengonversi list object menjadi list dictionary menggunakan method tampilkan_info()
    data_render = [mhs.tampilkan_info() for mhs in daftar_mahasiswa]
    return render_template('hasil.html', mahasiswa_list=data_render)

# --- PERBAIKAN DI SINI: Ditentukan host & port eksplisit ---
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)