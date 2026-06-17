from flask import Flask, render_template, jsonify, request, session, redirect, url_for
import json, os, hashlib
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'uhamka-secret-2024'

DATA_DIR = 'data'
os.makedirs(DATA_DIR, exist_ok=True)

# ── Seed Data ────────────────────────────────────────────────────────────────
def seed_data():
    students_path = f'{DATA_DIR}/students.json'
    if not os.path.exists(students_path):
        students = [
            {
                "nim": "2303045007", "nama": "ADAM MAULANA",
                "angkatan": "2023", "prodi": "Sistem dan Teknologi Informasi",
                "fakultas": "Teknik", "jenjang": "S1",
                "batas_studi": "Semester Genap 2029/2030",
                "dosen_pa": "Dr. Ahmad Fauzi, M.Kom",
                "alamat": "Jl. Merdeka No. 12, Jakarta Timur",
                "telp": "081234567890", "email": "Adamm@SCI.ac.id",
                "ipk": 3.75, "sks_lulus": 72, "sks_tempuh": 74,
                "semester_aktif": 4,
                "password": hashlib.md5("password123".encode()).hexdigest()
            },
            {
                "nim": "2303045008", "nama": "SITI RAHAYU",
                "angkatan": "2023", "prodi": "Sistem dan Teknologi Informasi",
                "fakultas": "Teknik", "jenjang": "S1",
                "batas_studi": "Semester Genap 2029/2030",
                "dosen_pa": "Dr. Ahmad Fauzi, M.Kom",
                "alamat": "Jl. Sudirman No. 5, Jakarta Selatan",
                "telp": "082345678901", "email": "siti@uhamka.ac.id",
                "ipk": 3.45, "sks_lulus": 68, "sks_tempuh": 70,
                "semester_aktif": 4,
                "password": hashlib.md5("password123".encode()).hexdigest()
            }
        ]
        json.dump(students, open(students_path, 'w'), indent=2, ensure_ascii=False)

    khs_path = f'{DATA_DIR}/khs.json'
    if not os.path.exists(khs_path):
        khs = {
            "2303045007": [
                {
                    "semester": 1, "tahun_akademik": "2023/2024 Ganjil",
                    "sks_tempuh": 20, "sks_lulus": 20, "ip": 3.85,
                    "matakuliah": [
                        {"kode":"STI101","nama":"Matematika Diskrit","sks":3,"nilai_angka":90,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI102","nama":"Algoritma & Pemrograman","sks":4,"nilai_angka":88,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI103","nama":"Pengantar Teknologi Informasi","sks":3,"nilai_angka":85,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI104","nama":"Kalkulus","sks":3,"nilai_angka":78,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI105","nama":"Bahasa Indonesia","sks":2,"nilai_angka":92,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI106","nama":"Pendidikan Agama Islam","sks":2,"nilai_angka":95,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI107","nama":"Pendidikan Pancasila","sks":2,"nilai_angka":80,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI108","nama":"Bahasa Inggris I","sks":2,"nilai_angka":83,"nilai_huruf":"A-","bobot":3.75},
                    ]
                },
                {
                    "semester": 2, "tahun_akademik": "2023/2024 Genap",
                    "sks_tempuh": 20, "sks_lulus": 20, "ip": 3.80,
                    "matakuliah": [
                        {"kode":"STI201","nama":"Struktur Data","sks":4,"nilai_angka":87,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI202","nama":"Basis Data","sks":4,"nilai_angka":85,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI203","nama":"Jaringan Komputer","sks":3,"nilai_angka":82,"nilai_huruf":"A-","bobot":3.75},
                        {"kode":"STI204","nama":"Statistika","sks":3,"nilai_angka":78,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI205","nama":"Logika Matematika","sks":2,"nilai_angka":90,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI206","nama":"Bahasa Inggris II","sks":2,"nilai_angka":86,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI207","nama":"Al-Islam & Kemuhammadiyahan I","sks":2,"nilai_angka":93,"nilai_huruf":"A","bobot":4.0},
                    ]
                },
                {
                    "semester": 3, "tahun_akademik": "2024/2025 Ganjil",
                    "sks_tempuh": 20, "sks_lulus": 20, "ip": 3.72,
                    "matakuliah": [
                        {"kode":"STI301","nama":"Pemrograman Web","sks":4,"nilai_angka":88,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI302","nama":"Rekayasa Perangkat Lunak","sks":3,"nilai_angka":80,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI303","nama":"Sistem Operasi","sks":3,"nilai_angka":82,"nilai_huruf":"A-","bobot":3.75},
                        {"kode":"STI304","nama":"Keamanan Informasi","sks":3,"nilai_angka":79,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI305","nama":"Analisis & Desain Sistem","sks":3,"nilai_angka":85,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI306","nama":"Al-Islam & Kemuhammadiyahan II","sks":2,"nilai_angka":94,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI307","nama":"Kewirausahaan","sks":2,"nilai_angka":87,"nilai_huruf":"A","bobot":4.0},
                    ]
                },
                {
                    "semester": 4, "tahun_akademik": "2024/2025 Genap",
                    "sks_tempuh": 14, "sks_lulus": 14, "ip": 3.65,
                    "matakuliah": [
                        {"kode":"STI401","nama":"Machine Learning","sks":4,"nilai_angka":86,"nilai_huruf":"A","bobot":4.0},
                        {"kode":"STI402","nama":"Cloud Computing","sks":3,"nilai_angka":80,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI403","nama":"Manajemen Proyek TI","sks":3,"nilai_angka":78,"nilai_huruf":"B+","bobot":3.5},
                        {"kode":"STI404","nama":"Big Data Analytics","sks":3,"nilai_angka":82,"nilai_huruf":"A-","bobot":3.75},
                        {"kode":"STI405","nama":"Etika Profesi","sks":2,"nilai_angka":88,"nilai_huruf":"A","bobot":4.0},
                    ]
                }
            ]
        }
        json.dump(khs, open(khs_path, 'w'), indent=2, ensure_ascii=False)

    krs_path = f'{DATA_DIR}/krs.json'
    if not os.path.exists(krs_path):
        krs = {
            "2303045007": {
                "tahun_akademik": "2024/2025 Genap",
                "semester": 4,
                "status": "Disetujui",
                "tanggal_pengisian": "2025-02-10",
                "matakuliah": [
                    {"kode":"STI401","nama":"Machine Learning","sks":4,"hari":"Senin","jam":"08:00-10:30","ruang":"G.301","dosen":"Dr. Rini Setiawati, M.T"},
                    {"kode":"STI402","nama":"Cloud Computing","sks":3,"hari":"Selasa","jam":"10:00-12:00","ruang":"Lab.2","dosen":"Ir. Budi Santoso, M.Kom"},
                    {"kode":"STI403","nama":"Manajemen Proyek TI","sks":3,"hari":"Rabu","jam":"13:00-15:00","ruang":"G.205","dosen":"Dr. Hendra Kusuma, M.M"},
                    {"kode":"STI404","nama":"Big Data Analytics","sks":3,"hari":"Kamis","jam":"08:00-10:00","ruang":"Lab.3","dosen":"Dr. Dewi Lestari, M.T"},
                    {"kode":"STI405","nama":"Etika Profesi","sks":2,"hari":"Jumat","jam":"09:00-10:30","ruang":"G.102","dosen":"Drs. Wahyu Hidayat, M.Pd"},
                ]
            }
        }
        json.dump(krs, open(krs_path, 'w'), indent=2, ensure_ascii=False)

    jadwal_path = f'{DATA_DIR}/jadwal.json'
    if not os.path.exists(jadwal_path):
        jadwal = {
            "2303045007": [
                {"hari":"Senin","jam":"08:00-10:30","matakuliah":"Machine Learning","ruang":"G.301","dosen":"Dr. Rini Setiawati, M.T","sks":4},
                {"hari":"Selasa","jam":"10:00-12:00","matakuliah":"Cloud Computing","ruang":"Lab.2","dosen":"Ir. Budi Santoso, M.Kom","sks":3},
                {"hari":"Rabu","jam":"13:00-15:00","matakuliah":"Manajemen Proyek TI","ruang":"G.205","dosen":"Dr. Hendra Kusuma, M.M","sks":3},
                {"hari":"Kamis","jam":"08:00-10:00","matakuliah":"Big Data Analytics","ruang":"Lab.3","dosen":"Dr. Dewi Lestari, M.T","sks":3},
                {"hari":"Jumat","jam":"09:00-10:30","matakuliah":"Etika Profesi","ruang":"G.102","dosen":"Drs. Wahyu Hidayat, M.Pd","sks":2},
            ]
        }
        json.dump(jadwal, open(jadwal_path, 'w'), indent=2, ensure_ascii=False)

    kehadiran_path = f'{DATA_DIR}/kehadiran.json'
    if not os.path.exists(kehadiran_path):
        kehadiran = {
            "2303045007": [
                {"matakuliah":"Machine Learning","kode":"STI401","total_pertemuan":14,"hadir":13,"izin":1,"alpha":0,"persen":92.9},
                {"matakuliah":"Cloud Computing","kode":"STI402","total_pertemuan":14,"hadir":12,"izin":1,"alpha":1,"persen":85.7},
                {"matakuliah":"Manajemen Proyek TI","kode":"STI403","total_pertemuan":14,"hadir":14,"izin":0,"alpha":0,"persen":100.0},
                {"matakuliah":"Big Data Analytics","kode":"STI404","total_pertemuan":14,"hadir":11,"izin":2,"alpha":1,"persen":78.6},
                {"matakuliah":"Etika Profesi","kode":"STI405","total_pertemuan":14,"hadir":14,"izin":0,"alpha":0,"persen":100.0},
            ]
        }
        json.dump(kehadiran, open(kehadiran_path, 'w'), indent=2, ensure_ascii=False)

    kurikulum_path = f'{DATA_DIR}/kurikulum.json'
    if not os.path.exists(kurikulum_path):
        kurikulum = {
            "prodi": "Sistem dan Teknologi Informasi",
            "total_sks": 144,
            "kelompok": [
                {
                    "nama": "Mata Kuliah Wajib Umum",
                    "sks": 10,
                    "matakuliah": [
                        {"kode":"MPK101","nama":"Pendidikan Agama Islam","sks":2,"semester":1},
                        {"kode":"MPK102","nama":"Pendidikan Pancasila","sks":2,"semester":1},
                        {"kode":"MPK103","nama":"Bahasa Indonesia","sks":2,"semester":1},
                        {"kode":"MPK104","nama":"Bahasa Inggris I","sks":2,"semester":1},
                        {"kode":"MPK105","nama":"Kewirausahaan","sks":2,"semester":3},
                    ]
                },
                {
                    "nama": "Mata Kuliah Al-Islam & Kemuhammadiyahan",
                    "sks": 8,
                    "matakuliah": [
                        {"kode":"AIK101","nama":"Al-Islam & Kemuhammadiyahan I","sks":2,"semester":2},
                        {"kode":"AIK102","nama":"Al-Islam & Kemuhammadiyahan II","sks":2,"semester":3},
                        {"kode":"AIK103","nama":"Al-Islam & Kemuhammadiyahan III","sks":2,"semester":4},
                        {"kode":"AIK104","nama":"Al-Islam & Kemuhammadiyahan IV","sks":2,"semester":5},
                    ]
                },
                {
                    "nama": "Mata Kuliah Wajib Prodi",
                    "sks": 100,
                    "matakuliah": [
                        {"kode":"STI101","nama":"Matematika Diskrit","sks":3,"semester":1},
                        {"kode":"STI102","nama":"Algoritma & Pemrograman","sks":4,"semester":1},
                        {"kode":"STI103","nama":"Pengantar Teknologi Informasi","sks":3,"semester":1},
                        {"kode":"STI201","nama":"Struktur Data","sks":4,"semester":2},
                        {"kode":"STI202","nama":"Basis Data","sks":4,"semester":2},
                        {"kode":"STI203","nama":"Jaringan Komputer","sks":3,"semester":2},
                        {"kode":"STI301","nama":"Pemrograman Web","sks":4,"semester":3},
                        {"kode":"STI302","nama":"Rekayasa Perangkat Lunak","sks":3,"semester":3},
                        {"kode":"STI401","nama":"Machine Learning","sks":4,"semester":4},
                        {"kode":"STI402","nama":"Cloud Computing","sks":3,"semester":4},
                        {"kode":"STI501","nama":"Skripsi","sks":6,"semester":8},
                    ]
                },
                {
                    "nama": "Mata Kuliah Pilihan",
                    "sks": 12,
                    "matakuliah": [
                        {"kode":"PIL101","nama":"Computer Vision","sks":3,"semester":6},
                        {"kode":"PIL102","nama":"Natural Language Processing","sks":3,"semester":6},
                        {"kode":"PIL103","nama":"IoT & Embedded Systems","sks":3,"semester":7},
                        {"kode":"PIL104","nama":"Blockchain Technology","sks":3,"semester":7},
                    ]
                },
            ]
        }
        json.dump(kurikulum, open(kurikulum_path, 'w'), indent=2, ensure_ascii=False)

    pengumuman_path = f'{DATA_DIR}/pengumuman.json'
    if not os.path.exists(pengumuman_path):
        pengumuman = [
            {"id":1,"judul":"Pengisian KRS Semester Ganjil 2025/2026","tanggal":"2025-06-01","kategori":"Akademik","isi":"Pengisian KRS untuk semester ganjil 2025/2026 akan dibuka mulai tanggal 15 Juni 2025. Mahasiswa diwajibkan melunasi SPP sebelum pengisian KRS.","penting":True},
            {"id":2,"judul":"Jadwal UAS Semester Genap 2024/2025","tanggal":"2025-05-28","kategori":"Ujian","isi":"Ujian Akhir Semester Genap 2024/2025 akan dilaksanakan pada 16-27 Juni 2025. Mahasiswa wajib hadir minimal 75% untuk bisa mengikuti UAS.","penting":True},
            {"id":3,"judul":"Seminar Nasional Teknologi Informasi 2025","tanggal":"2025-05-20","kategori":"Kegiatan","isi":"Fakultas Teknik UHAMKA menyelenggarakan Seminar Nasional Teknologi Informasi 2025 dengan tema AI & Digital Transformation pada 10 Juli 2025.","penting":False},
            {"id":4,"judul":"Batas Akhir Pembayaran SPP","tanggal":"2025-05-15","kategori":"Keuangan","isi":"Batas akhir pembayaran SPP semester genap 2024/2025 adalah tanggal 30 Juni 2025. Mahasiswa yang terlambat membayar akan dikenakan denda.","penting":True},
            {"id":5,"judul":"Pendaftaran Beasiswa Prestasi","tanggal":"2025-05-10","kategori":"Beasiswa","isi":"Dibuka pendaftaran beasiswa prestasi akademik untuk mahasiswa dengan IPK ≥ 3.50. Pendaftaran dibuka hingga 20 Juni 2025.","penting":False},
        ]
        json.dump(pengumuman, open(pengumuman_path, 'w'), indent=2, ensure_ascii=False)

seed_data()

# ── Helpers ──────────────────────────────────────────────────────────────────
def get_students(): return json.load(open(f'{DATA_DIR}/students.json', encoding='utf-8'))
def get_student(nim): return next((s for s in get_students() if s['nim'] == nim), None)
def get_khs(nim): return json.load(open(f'{DATA_DIR}/khs.json', encoding='utf-8')).get(nim, [])
def get_krs(nim): return json.load(open(f'{DATA_DIR}/krs.json', encoding='utf-8')).get(nim)
def get_jadwal(nim): return json.load(open(f'{DATA_DIR}/jadwal.json', encoding='utf-8')).get(nim, [])
def get_kehadiran(nim): return json.load(open(f'{DATA_DIR}/kehadiran.json', encoding='utf-8')).get(nim, [])

# ── Auth ─────────────────────────────────────────────────────────────────────
@app.route('/', methods=['GET'])
def root(): return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json(force=True)
        nim = data.get('nim', '').strip()
        pwd = hashlib.md5(data.get('password', '').encode()).hexdigest()
        student = get_student(nim)
        if student and student['password'] == pwd:
            session['nim'] = nim
            return jsonify({'success': True, 'nama': student['nama']})
        return jsonify({'success': False, 'message': 'NIM atau password salah'}), 401
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'nim' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

# ── Pages ────────────────────────────────────────────────────────────────────
@app.route('/dashboard')
@login_required
def dashboard(): return render_template('dashboard.html')

@app.route('/khs')
@login_required
def khs(): return render_template('khs.html')

@app.route('/krs')
@login_required
def krs(): return render_template('krs.html')

@app.route('/transkrip')
@login_required
def transkrip(): return render_template('transkrip.html')

@app.route('/kehadiran')
@login_required
def kehadiran_page(): return render_template('kehadiran.html')

@app.route('/kurikulum')
@login_required
def kurikulum_page(): return render_template('kurikulum.html')

@app.route('/jadwal')
@login_required
def jadwal_page(): return render_template('jadwal.html')

@app.route('/pengumuman')
@login_required
def pengumuman_page(): return render_template('pengumuman.html')

@app.route('/biodata')
@login_required
def biodata_page(): return render_template('biodata.html')

# ── API ───────────────────────────────────────────────────────────────────────
@app.route('/api/me')
@login_required
def api_me():
    nim = session['nim']
    student = get_student(nim)
    khs_data = get_khs(nim)
    total_sks = sum(s['sks_lulus'] for s in khs_data)
    return jsonify({**student, 'total_sks_lulus': total_sks, 'password': None})

@app.route('/api/khs')
@login_required
def api_khs():
    return jsonify(get_khs(session['nim']))

@app.route('/api/krs')
@login_required
def api_krs():
    return jsonify(get_krs(session['nim']))

@app.route('/api/jadwal')
@login_required
def api_jadwal():
    return jsonify(get_jadwal(session['nim']))

@app.route('/api/kehadiran')
@login_required
def api_kehadiran():
    return jsonify(get_kehadiran(session['nim']))

@app.route('/api/kurikulum')
@login_required
def api_kurikulum():
    return jsonify(json.load(open(f'{DATA_DIR}/kurikulum.json', encoding='utf-8')))

@app.route('/api/pengumuman')
@login_required
def api_pengumuman():
    return jsonify(json.load(open(f'{DATA_DIR}/pengumuman.json', encoding='utf-8')))

@app.route('/api/transkrip')
@login_required
def api_transkrip():
    nim = session['nim']
    student = get_student(nim)
    khs_data = get_khs(nim)
    all_mk = []
    for sem in khs_data:
        for mk in sem['matakuliah']:
            all_mk.append({**mk, 'semester': sem['semester'], 'tahun': sem['tahun_akademik']})
    total_sks = sum(s['sks_lulus'] for s in khs_data)
    ipk = round(sum(
        mk['bobot'] * mk['sks'] for s in khs_data for mk in s['matakuliah']
    ) / max(total_sks, 1), 2)
    return jsonify({'student': student, 'matakuliah': all_mk, 'total_sks': total_sks, 'ipk': ipk})

@app.route('/api/ubah-password', methods=['POST'])
@login_required
def ubah_password():
    data = request.get_json(force=True)
    nim = session['nim']
    students = get_students()
    student = next((s for s in students if s['nim'] == nim), None)
    old_hash = hashlib.md5(data.get('password_lama','').encode()).hexdigest()
    if student['password'] != old_hash:
        return jsonify({'success': False, 'message': 'Password lama salah'}), 400
    new_hash = hashlib.md5(data.get('password_baru','').encode()).hexdigest()
    student['password'] = new_hash
    json.dump(students, open(f'{DATA_DIR}/students.json','w'), indent=2, ensure_ascii=False)
    return jsonify({'success': True})

if __name__ == '__main__':
    print("🎓 UHAMKA - Sistem Informasi Akademik")
    print("======================================")
    print("  http://localhost:5000")
    print("  NIM: 2303045007  |  Password: password123")
    print("======================================")
    app.run(debug=True, host='0.0.0.0', port=5000)
