#Dictionary adalah tipe data di Python yang menyimpan data dalam bentuk pasangan : key = value
Identitas_mahasiswa = {
    "nama": "Asti",
    "umur": 17,
    "prodi": "SISFO",
    "fakultas": "Teknik"
}

Identitas_mahasiswa["hobi"] = "Mendengarkan musik"
del Identitas_mahasiswa["umur"]
print(Identitas_mahasiswa)
