import json

jadwal_A = [
    {"hari":"Senin","jam":"08:00-10:30","matakuliah":"Machine Learning","ruang":"G.301","dosen":"Dr. Rini Setiawati, M.T","sks":4},
    {"hari":"Selasa","jam":"10:00-12:00","matakuliah":"Cloud Computing","ruang":"Lab.2","dosen":"Ir. Budi Santoso, M.Kom","sks":3},
    {"hari":"Rabu","jam":"13:00-15:00","matakuliah":"Manajemen Proyek TI","ruang":"G.205","dosen":"Dr. Hendra Kusuma, M.M","sks":3},
    {"hari":"Kamis","jam":"08:00-10:00","matakuliah":"Big Data Analytics","ruang":"Lab.3","dosen":"Dr. Dewi Lestari, M.T","sks":3},
    {"hari":"Jumat","jam":"09:00-10:30","matakuliah":"Etika Profesi","ruang":"G.102","dosen":"Drs. Wahyu Hidayat, M.Pd","sks":2}
]

jadwal_B = [
    {"hari":"Senin","jam":"10:00-12:30","matakuliah":"Pemrograman Mobile","ruang":"Lab.1","dosen":"Dr. Andi Wijaya, M.Kom","sks":4},
    {"hari":"Selasa","jam":"08:00-10:00","matakuliah":"Kecerdasan Buatan","ruang":"G.302","dosen":"Dr. Rini Setiawati, M.T","sks":3},
    {"hari":"Rabu","jam":"10:00-12:00","matakuliah":"Sistem Informasi Manajemen","ruang":"G.204","dosen":"Dr. Hendra Kusuma, M.M","sks":3},
    {"hari":"Kamis","jam":"13:00-15:00","matakuliah":"Pemrograman Web Lanjut","ruang":"Lab.2","dosen":"Ir. Budi Santoso, M.Kom","sks":3},
    {"hari":"Jumat","jam":"08:00-09:30","matakuliah":"Etika Profesi","ruang":"G.102","dosen":"Drs. Wahyu Hidayat, M.Pd","sks":2}
]

data = {}

for nim in range(2303045007, 2303045041):
    data[str(nim)] = jadwal_A

for nim in range(2303045041, 2303045077):
    data[str(nim)] = jadwal_B

with open("jadwal.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("jadwal.json berhasil dibuat")